import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import anvil.server
import anvil.pdf

@anvil.server.callable
def get_products():
  return app_tables.products.search()

@anvil.server.callable
def get_plants():
  return app_tables.plants.search()

@anvil.server.callable
def create_pdf(ordered_items, invoice_details):
  pdf = anvil.pdf.render_form("Invoice", ordered_items, invoice_details)
  return pdf

@anvil.server.callable
def get_customers():
  return app_tables.customers.search()