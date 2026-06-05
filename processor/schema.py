EVENT_SCHEMA = {
    "type": "object",

    "required": [
        "eventId",
        "tenantId",
        "eventType",
        "amount",
        "timestamp"
    ],

    "properties": {

        "eventId": {
            "type": "string"
        },

        "tenantId": {
            "type": "string"
        },

        "eventType": {
            "type": "string",
            "enum": [
                "OrderCreated",
                "PaymentDone",
                "RefundIssued"
            ]
        },

        "amount": {
            "type": "integer",
            "enum": [10,25,50,100,200]
        },

        "timestamp": {
            "type": "integer"
        }
    }
}