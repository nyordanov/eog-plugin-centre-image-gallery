from gi.repository import GObject, Eog

class CentreImageGalleryPlugin(GObject.Object, Eog.WindowActivatable):
	window = GObject.property(type=Eog.Window)

	def __init__(self):
		GObject.Object.__init__(self)

	def do_activate(self):
		self.thumb_view = self.window.get_thumb_view()
		self.pending = True

		self.handler_ids = [
			self.thumb_view.connect( 'selection-changed', self.selection_changed_cb ),
			# draw only re-centres once per selection change, so manual scrolling isn't undone
			self.thumb_view.connect( 'draw', self.draw_cb ),
		]

	def do_deactivate(self):
		for handler_id in self.handler_ids:
			self.thumb_view.disconnect(handler_id)

	def selection_changed_cb(self, view):
		self.pending = True
		self.centre(view)

	def draw_cb(self, view, cr):
		if self.pending:
			self.pending = False
			self.centre(view)

	@staticmethod
	def centre(view):
		try:
			view.scroll_to_path( view.get_selected_items()[0], True, 0.5, 0.5 )
		except IndexError:
			pass
