# The 8 MCP tools. Type hints create the input and output schemas.
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
from typing import TypedDict
from mcp.server.fastmcp import FastMCP, Context
from mcp.server.transport_security import TransportSecuritySettings
import auth, cart, orders, search

class Dish(TypedDict):
    dish_id: str; name: str; price: int; spice_level: int; restaurant_id: str
    restaurant: str; cuisine: str; rating: float; eta_minutes: int; safe: bool
class Cart(TypedDict):
    items: list[dict]; total: int; restaurant: str; eta_minutes: int; over_budget: bool
class Preview(Cart):
    confirmation_id: str; needs_extra_confirmation: bool
class Order(TypedDict):
    order_id: str; status: str; total: int

mcp = FastMCP("twiggy", stateless_http=True,
              transport_security=TransportSecuritySettings(enable_dns_rebinding_protection=False))

def who(ctx: Context):   # find the user from the bearer token
    header = ctx.request_context.request.headers.get("authorization", "")
    user = auth.user_from_token(header.removeprefix("Bearer "))
    if not user: raise ValueError("invalid token")
    return user

@mcp.tool()
def search_restaurants(ctx: Context, query: str = "", cuisine: str = "", max_price: int = 100000, max_eta: int = 1000,
                       min_spice: int = 1, min_rating: float = 0, exclude_allergens: list[str] = []) -> list[Dish]:
    """Find safe dishes from open restaurants in the user's city."""
    return search.search(who(ctx), query, cuisine, max_price, max_eta, min_spice, min_rating, exclude_allergens)

@mcp.tool()
def get_menu(ctx: Context, restaurant_id: str) -> list[Dish]:
    """Menu of one restaurant. safe=false means do not order it."""
    return search.menu(who(ctx), restaurant_id)

@mcp.tool()
def add_to_cart(ctx: Context, dish_id: str, quantity: int = 1, replace: bool = False) -> Cart:
    """Add a dish. replace=true sets the quantity, and 0 removes it."""
    return cart.add(who(ctx), dish_id, quantity, replace)

@mcp.tool()
def view_cart(ctx: Context) -> Cart:
    """Show the cart."""
    return cart.view(who(ctx))

@mcp.tool()
def preview_order(ctx: Context) -> Preview:
    """Show this to the user and wait for yes before place_order."""
    return orders.preview(who(ctx))

@mcp.tool()
def place_order(ctx: Context, confirmation_id: str, confirm_large: bool = False) -> Order:
    """Place only after the user said yes. confirm_large needs a second yes."""
    return orders.place(who(ctx), confirmation_id, confirm_large)

@mcp.tool()
def track_order(ctx: Context, order_id: str) -> Order:
    """Order status."""
    return orders.track(who(ctx), order_id)

@mcp.tool()
def cancel_order(ctx: Context, order_id: str) -> Order:
    """Cancel before cooking starts."""
    return orders.cancel(who(ctx), order_id)
