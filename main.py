main.py
import os import ccxt from telegram import Update from telegram.ext import Application, CommandHandler, ContextTypes
ALLOWED = int(os.environ ) MAX_USD = float(os.environ.get(“MAX_TRADE_USD”, “10”)) QUOTE = os.environ.get(“QUOTE”, “USD”) ex = getattr(ccxt, os.environ.get(“EXCHANGE_ID”, “coinbase”))({ “apiKey”: os.environ , “secret”: os.environ , “enableRateLimit”: True, })
def allowed(update: Update) -> bool: return update.effective_user is not None and update.effective_user.id == ALLOWED
async def price(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None: if not allowed(update): return symbol = context.args[0].upper() t = ex.fetch_ticker(f”{symbol}/{QUOTE}”) await update.message.reply_text(f”{symbol}: {t.get(‘last’)} {QUOTE}”)
async def buy(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None: if not allowed(update): return symbol, usd = context.args[0].upper(), float(context.args[1]) if usd <= 0 or usd > MAX_USD: await update.message.reply_text(f”Amount must be 0-{MAX_USD} {QUOTE}.”) return order = ex.create_market_buy_order_with_cost(f”{symbol}/{QUOTE}”, usd) await update.message.reply_text( f”Order {order.get(‘id’)}: status={order.get(‘status’)} “ f”filled={order.get(‘filled’)} avg={order.get(‘average’)}” )
def main() -> None: app = Application.builder().token(os.environ ).build() app.add_handler(CommandHandler(“price”, price)) app.add_handler(CommandHandler(“buy”, buy)) app.run_polling()
if name == “main”: main()
requirements.txt
python-telegram-bot==22.8 ccxt==4.5.93
