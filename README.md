# CALDOVA Notification Service

The notification service coordinates customer and merchant messaging for CALDOVA. It sends order updates through email, SMS, push notifications, and merchant webhooks so kitchens, couriers, and customers stay aligned from checkout to handoff.

## Features

- REST API for order status notifications
- Batch dispatcher for queued delivery events
- Channel routing by customer preferences and order state
- Branded email rendering with Jinja templates
- Merchant webhook delivery with retry metadata
- In-memory development store for local workflows

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
```

Create a `.env` file when you need to override local defaults:

```ini
CALDOVA_APP_NAME=CALDOVA-notification-service
CALDOVA_EMAIL_FROM=updates@caldova.io
```

## Usage

Run the API locally:

```powershell
.\.venv\Scripts\python -m uvicorn app.main:app --reload
```

Send an order notification:

```powershell
curl -X POST http://127.0.0.1:8000/v1/notifications/order-status `
  -H "Content-Type: application/json" `
  -d '{"order_id":"ord_4821","customer_id":"cus_91","status":"ready_for_pickup","customer":{"email":"maya@CALDOVA.io","phone":"+15550101010","push_token":"device-7"},"merchant_webhook":"https://merchant.CALDOVA.io/hooks/orders"}'
```

Check recent dispatches:

```powershell
curl http://127.0.0.1:8000/v1/notifications/recent
```
