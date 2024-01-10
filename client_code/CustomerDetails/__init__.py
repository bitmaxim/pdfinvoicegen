from ._anvil_designer import CustomerDetailsTemplate
from anvil import *
import anvil.server
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables

class CustomerDetails(CustomerDetailsTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run when the form opens.
    customers = anvil.server.call('get_customers')
    self.cust_dropdown.items = [(x['name'], x) for x in customers]

  def cust_dropdown_change(self, **event_args):
    if event_args['sender'].selected_value is not None:
      cust = dict(list(self.cust_dropdown.selected_value))
      for k, v in cust.items():
        self.item[k] = v
      self.refresh_data_bindings()
    else:
      self.item = {}



