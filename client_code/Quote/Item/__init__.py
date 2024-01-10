from ._anvil_designer import ItemTemplate
from anvil import *
import anvil.server
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables

class Item(ItemTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run when the form opens.

  def update_total(self, **event_args):
    if event_args['sender'].text is None:
      self.item['quantity'] = 0
    self.parent.raise_event('x-calculate-subtotal')
    self.refresh_data_bindings()

