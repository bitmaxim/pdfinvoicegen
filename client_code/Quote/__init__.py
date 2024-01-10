from ._anvil_designer import QuoteTemplate
from anvil import *
import anvil.server
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
from ..CustomerDetails import CustomerDetails
from ..Invoice import Invoice

class Quote(QuoteTemplate):
  def __init__(self, ordered_items, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run when the form opens.
    self.ordered_items = ordered_items
    self.repeating_panel_1.items = self.ordered_items
    self.repeating_panel_1.set_event_handler('x-calculate-subtotal', self.calculate_subtotal)
    self.calculate_subtotal()
    
  def calculate_subtotal(self, **event_args):
    subtotal = sum([int(x['product']['price']) * int(x['quantity']) for x in self.ordered_items])
    self.subtotal_label.text = f"SUBTOTAL: ${subtotal:,}"
    

  def invoice_button_click(self, **event_args):
    invoice_details = {}
    if alert(CustomerDetails(item=invoice_details), 
             buttons=[('Create invoice', True),('Cancel', False)], 
             large=True):
      open_form('Invoice', self.ordered_items, invoice_details)
      pdf = anvil.server.call('create_pdf', self.ordered_items, invoice_details)
      download(pdf)

  def link_1_click(self, **event_args):
    """This method is called when the link is clicked"""
    open_form('Homepage', cart_items=self.ordered_items)

