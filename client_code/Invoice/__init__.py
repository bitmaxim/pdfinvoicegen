from ._anvil_designer import InvoiceTemplate
from anvil import *
import anvil.server
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
from datetime import datetime

class Invoice(InvoiceTemplate):
  def __init__(self, ordered_items, invoice_details, **properties):
    # Set Form properties and Data Bindings.
    self.invoice_details = invoice_details
    self.ordered_items = ordered_items
    self.init_components(**properties)

    # Any code you write here will run when the form opens.
    self.repeating_panel_1.items = self.ordered_items
    subtotal = sum([int(x['product']['price']) * int(x['quantity']) for x in ordered_items])
    self.subtotal_label.text = f"SUBTOTAL: ${subtotal:,}"
    self.date_label.text = f"Date: {datetime.today():%d %b %Y}"

  def link_1_click(self, **event_args):
    open_form('Homepage', cart_items=self.ordered_items)

