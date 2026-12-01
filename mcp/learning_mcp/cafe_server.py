fro mcp.server import MCPServer
from cafe_data import MENU,COUPONS
from pydantic import baseModel 



mcp = MCPServer(
    "charminar cafe",
    instructions="order food from charminar cafe in hyderabad: read the menu "


ORDERS : dict[str,dict] = {}


@mcp.resource("cafe://menu")
def menu_card() ->str:
    """The full charminar cafe menu card with prices, veg/non-veg and spice level."""
    lines = ["Charminar Cafe Menu:"]

def today_specials() -> str:
    pass

def cafe_policy() -> str:
    pass


@mcp.resource("cafe://order/order_id")
def order_reciept(order_id:str) -> str:
   pass

class OrderLine(BaseModel):
    item: str
    quantity: int
    price: float

class OrderConformation(BaseModel):
    order_id: str
    total_amount: float|int
    discount_applied: float
    final_amount: float
    estimated_time: str


@mcp.tool()
def oeder_status(order_id:str) -> str:
   pass
@mcp.tool()
def place_order(customer:str,items:list[OrderLine],table_no:str) -> str:
   pass
    
@mcp.tool()
def apply_coupon(order_id:str,coupon_code:str) -> OrderConformation:
   pass

@mcp.tool()
def track_order(order_id:str) -> order_status:
   pass


   
if __name__ == "__main__":

     mcp.run("stdio")