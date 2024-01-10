from ._anvil_designer import HomepageTemplate
from anvil import *
import anvil.server
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
from .Product import Product

class Homepage(HomepageTemplate):
  def __init__(self, cart_items=None, **properties):
    # Set Form properties and Data Bindings.
    self.cart_items = cart_items or []
    self.init_components(**properties)

    # Any code you write here will run when the form opens.
    products = anvil.server.call('get_plants')
      
    for p in products:
      self.flexer_1.add_component(Product(item=p))
      
  def add_to_cart(self, item):
    self.cart_items.append(item)
    self.refresh_data_bindings()

  def cart_label_click(self, **event_args):
    if self.cart_items:
      open_form('Quote', ordered_items=self.cart_items)






