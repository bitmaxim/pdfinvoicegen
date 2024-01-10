from ._anvil_designer import ProductTemplate
from anvil import *
import anvil.server
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables

class Product(ProductTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run when the form opens.
    

  def add_to_cart_button_click(self, **event_args):
    if self.quantity_box.text:
      get_open_form().add_to_cart({'product':self.item, 'quantity':self.quantity_box.text})
      self.quantity_box.text = ""
      self.add_to_cart_button.visible = False
      self.added_button.visible = True
      self.timer_1.interval = 1
    else:
      alert("Please specify a quantity")
    

  def timer_1_tick(self, **event_args):
    self.add_to_cart_button.visible = True
    self.added_button.visible = False
    self.timer_1.interval = 0




