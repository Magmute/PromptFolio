from app.core.agents import AGENTS

# MongoDB initialization data for testing purpose
mongo_init_data = [
    {
        "collection": "user",
        "documents": [
            {
                "_id": "507f1f77bcf86cd799439011",
                "name": "John Doe",
                "avatar": "data:image/jpeg;base64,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",
                "email": "john.doe@example.com",
                "phone": "+1 (555) 123-4567",
                "bio": "Senior Financial Analyst with 8+ years of experience in quantitative trading and market analysis. Passionate about AI-driven investment strategies.",
                "first_name": "John",
                "last_name": "Doe",
                "country": "United States",
                "city_state": "New York, NY",
                "postal_code": "10001",
                "tax_id": "US123456789",
                "facebook_url": "https://www.facebook.com/john.doe",
                "twitter_url": "https://x.com/johndoe",
                "linkedin_url": "https://www.linkedin.com/in/johndoe",
                "instagram_url": "https://instagram.com/johndoe",
            },
            {
                "_id": "507f1f77bcf86cd799439012",
                "name": "Tommy Smith",
                "avatar": "data:image/jpeg;base64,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",
                "email": "tommy.smith@example.com",
                "phone": "+1 (555) 987-6543",
                "bio": "Data Scientist specializing in machine learning for financial markets. Expert in Python, TensorFlow, and quantitative analysis.",
                "first_name": "Tommy",
                "last_name": "Smith",
                "country": "United States",
                "city_state": "San Francisco, CA",
                "postal_code": "94102",
                "tax_id": "US987654321",
                "facebook_url": "https://www.facebook.com/tommy.smith",
                "twitter_url": "https://x.com/tommysmith",
                "linkedin_url": "https://www.linkedin.com/in/tommysmith",
                "instagram_url": "https://instagram.com/tommysmith",
            },
        ],
    },
    {
        "collection": "project",
        "documents": [
            {
                "_id": "507f1f77bcf86cd799439013",
                "name": "AI Trading Bot",
                "description": "Automated trading system using machine learning",
            },
            {
                "_id": "507f1f77bcf86cd799439014",
                "name": "Market Analysis Dashboard",
                "description": "Realtime market data visualization platform",
            },
        ],
    },
    {
        "collection": "project_member",
        "documents": [
            {
                "_id": "507f1f77bcf86cd799439021",
                "project_id": "507f1f77bcf86cd799439013",
                "user_id": "507f1f77bcf86cd799439011",
                "role": "admin",
            },
            {
                "_id": "507f1f77bcf86cd799439022",
                "project_id": "507f1f77bcf86cd799439013",
                "user_id": "507f1f77bcf86cd799439012",
                "role": "member",
            },
            {
                "_id": "507f1f77bcf86cd799439023",
                "project_id": "507f1f77bcf86cd799439014",
                "user_id": "507f1f77bcf86cd799439011",
                "role": "admin",
            },
        ],
    },
    {
        "collection": "watch_stock",
        "documents": [
            {
                "_id": '68addccc13a64b0c2f621e5e',
                "symbol": 'AAPL',
                "name": 'Apple Inc.',
                "project_id": '507f1f77bcf86cd799439013',
                "user_id": '507f1f77bcf86cd799439011',
            },
            {
                "_id": '68addccc13a64b0c2f621e5f',
                "symbol": 'TSLA',
                "name": 'Tesla Inc.',
                "project_id": '507f1f77bcf86cd799439013',
                "user_id": '507f1f77bcf86cd799439011',
            }
        ],
    },
    {
        "collection": "portfolio",
        "documents": [
            {
                "_id": "688117629558791f25b18206",
                "name": "default",
                "cash": 10000,
                "margin_requirement": 0.5,
                "positions": [{"ticker": "AAPL", "shares": 0, "costBasis": 0}],
                "realized_gains": [],
                "project_id": "507f1f77bcf86cd799439013",
            },
        ],
    },
    {
        "collection": "agent",
        "documents": AGENTS,
    },
    {
        "collection": "data_source",
        "documents": [
            {
                "_id": "507f1f77bcf86cd799439017",
                "name": "FinancialDataset",
                "project_id": "507f1f77bcf86cd799439013",
                "extra_headers": {},
                "description": "FinancialDataset",
                "swagger_json": {
  "openapi": "3.0.1",
  "info": {
    "title": "Financial Datasets API",
    "description": "Stock market API with real-time and historical financial data for 30,000+ tickers over 30+ years. Financial statements, equity prices, insider trades, SEC filings, and more.",
    "version": "1.0.0",
    "license": {
      "name": "MIT",
      "url": "https://opensource.org/licenses/MIT"
    },
    "contact": {
      "name": "API Support",
      "url": "https://financialdatasets.ai/support",
      "email": "support@financialdatasets.ai"
    },
    "termsOfService": "https://financialdatasets.ai/terms"
  },
  "servers": [
    {
      "url": "https://api.financialdatasets.ai/",
      "description": "Production server"
    }
  ],
  "tags": [
    {
      "name": "Financial Statements",
      "description": "Access to income statements, balance sheets, and cash flow statements"
    },
    {
      "name": "Market Data",
      "description": "Real-time and historical price data"
    },
    {
      "name": "Company Information",
      "description": "Company facts like ticker, name, and description"
    },
    {
      "name": "Earnings",
      "description": "Earnings press releases and related data"
    },
    {
      "name": "Crypto",
      "description": "Cryptocurrency price data and market information"
    },
    {
      "name": "News",
      "description": "Real-time and historical news articles"
    },
    {
      "name": "SEC Filings",
      "description": "SEC filings and regulatory documents"
    },
    {
      "name": "Insider Trades",
      "description": "Insider trading activity and transactions"
    },
    {
      "name": "Institutional Ownership",
      "description": "Equity holdings of investment managers"
    },
    {
      "name": "Financial Metrics",
      "description": "Financial ratios, metrics, and key performance indicators"
    }
  ],
  "security": [
    {
      "X-API-KEY": []
    }
  ],
  "paths": {
    "/financials/search": {
      "post": {
        "tags": ["Financial Statements"],
        "operationId": "searchFinancials",
        "summary": "Search financial statements",
        "description": "Search for financial data across income statements, balance sheets, and cash flow statements using filters.",
        "requestBody": {
          "required": True,
          "content": {
            "application/json": {
              "schema": {
                "$ref": "#/components/schemas/SearchFiltersRequest"
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Successful search response",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/FinancialsSearchResponse"
                }
              }
            }
          },
          "400": {
            "$ref": "#/components/responses/BadRequestError"
          },
          "401": {
            "$ref": "#/components/responses/UnauthorizedError"
          },
          "402": {
            "$ref": "#/components/responses/PaymentRequiredError"
          },
          "404": {
            "$ref": "#/components/responses/NotFoundError"
          }
        }
      }
    },
    "/financials/search/line-items": {
      "post": {
        "tags": ["Financial Statements"],
        "operationId": "searchLineItems",
        "summary": "Search specific financial metrics",
        "description": "Search for specific financial metrics across income statements, balance sheets, and cash flow statements.",
        "requestBody": {
          "required": True,
          "content": {
            "application/json": {
              "schema": {
                "$ref": "#/components/schemas/SearchLineItemsRequest"
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Successful search response",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/FinancialsSearchResponse"
                }
              }
            }
          },
          "400": {
            "$ref": "#/components/responses/BadRequestError"
          },
          "401": {
            "$ref": "#/components/responses/UnauthorizedError"
          },
          "402": {
            "$ref": "#/components/responses/PaymentRequiredError"
          },
          "404": {
            "$ref": "#/components/responses/NotFoundError"
          }
        }
      }
    },
    "/insider-trades": {
      "get": {
        "tags": ["Insider Trades"],
        "operationId": "getInsiderTrades",
        "summary": "Get insider trades",
        "description": "Get insider trades like buys and sells for a ticker by a company insider.",
        "parameters": [
          {
            "name": "ticker",
            "in": "query",
            "description": "The ticker symbol of the company.",
            "required": True,
            "schema": {
              "type": "string"
            }
          },
          {
            "name": "limit",
            "in": "query",
            "description": "The maximum number of transactions to return (default: 10).",
            "required": False,
            "schema": {
              "type": "integer",
              "default": 10
            }
          }
        ],
        "responses": {
          "200": {
            "description": "Insider trades response",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/InsiderTradesResponse"
                }
              }
            }
          },
          "400": {
            "$ref": "#/components/responses/BadRequestError"
          },
          "401": {
            "$ref": "#/components/responses/UnauthorizedError"
          },
          "402": {
            "$ref": "#/components/responses/PaymentRequiredError"
          },
          "404": {
            "$ref": "#/components/responses/NotFoundError"
          }
        }
      }
    },
    "/institutional-ownership": {
      "get": {
        "tags": ["Institutional Ownership"],
        "operationId": "getInstitutionalOwnership",
        "summary": "Get the equity holdings of an investment manager",
        "description": "Get institutional ownership by investor or ticker. Requires either investor or ticker parameter, but not both.",
        "parameters": [
          {
            "name": "investor",
            "in": "query",
            "description": "The name of the investment manager",
            "schema": {
              "type": "string"
            }
          },
          {
            "name": "ticker",
            "in": "query",
            "description": "The ticker symbol, if queried by investor.",
            "schema": {
              "type": "string"
            }
          },
          {
            "name": "limit",
            "in": "query",
            "description": "The maximum number of holdings to return (default: 10).",
            "required": False,
            "schema": {
              "type": "integer",
              "default": 10
            }
          }
        ],
        "responses": {
          "200": {
            "description": "Institutional ownership response",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/InstitutionalOwnershipResponse"
                }
              }
            }
          },
          "400": {
            "$ref": "#/components/responses/BadRequestError"
          },
          "401": {
            "$ref": "#/components/responses/UnauthorizedError"
          },
          "402": {
            "$ref": "#/components/responses/PaymentRequiredError"
          },
          "404": {
            "$ref": "#/components/responses/NotFoundError"
          }
        }
      }
    },
    "/company/facts": {
      "get": {
        "tags": ["Company Information"],
        "operationId": "getCompanyFacts",
        "summary": "Get company facts",
        "description": "Get company facts for a ticker.",
        "parameters": [
          {
            "name": "ticker",
            "in": "query",
            "description": "The ticker symbol.",
            "required": False,
            "schema": {
              "type": "string"
            }
          },
          {
            "name": "cik",
            "in": "query",
            "description": "The CIK of the company.",
            "required": False,
            "schema": {
              "type": "string"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "Company facts response",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/CompanyFactsResponse"
                }
              }
            }
          },
          "400": {
            "$ref": "#/components/responses/BadRequestError"
          },
          "401": {
            "$ref": "#/components/responses/UnauthorizedError"
          },
          "404": {
            "$ref": "#/components/responses/NotFoundError"
          }
        }
      }
    },
    "/filings": {
      "get": {
        "tags": ["SEC Filings"],
        "operationId": "getFilings",
        "summary": "Get SEC filings",
        "description": "Get SEC filings for a company.",
        "parameters": [
          {
            "name": "cik",
            "in": "query",
            "description": "The Central Index Key (CIK) of the company.",
            "required": False,
            "schema": {
              "type": "string"
            }
          },
          {
            "name": "ticker",
            "in": "query",
            "description": "The ticker symbol.",
            "required": False,
            "schema": {
              "type": "string"
            }
          },
          {
            "name": "filing_type",
            "in": "query",
            "description": "The type of filing.",
            "required": False,
            "schema": {
              "type": "string",
              "enum": ["10-K", "10-Q", "8-K", "4", "144"]
            }
          }
        ],
        "responses": {
          "200": {
            "description": "SEC filings response",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/FilingsResponse"
                }
              }
            }
          },
          "400": {
            "$ref": "#/components/responses/BadRequestError"
          },
          "401": {
            "$ref": "#/components/responses/UnauthorizedError"
          },
          "402": {
            "$ref": "#/components/responses/PaymentRequiredError"
          },
          "404": {
            "$ref": "#/components/responses/NotFoundError"
          }
        }
      }
    },
    "/filings/items": {
      "get": {
        "tags": ["SEC Filings"],
        "operationId": "getFilingItems",
        "summary": "Get SEC filing items",
        "description": "Get SEC filing items for a company.",
        "parameters": [
          {
            "name": "ticker",
            "in": "query",
            "description": "The ticker symbol.",
            "required": True,
            "schema": {
              "type": "string"
            }
          },
          {
            "name": "filing_type",
            "in": "query",
            "description": "The type of filing.",
            "required": True,
            "schema": {
              "type": "string",
              "enum": ["10-K", "10-Q"]
            }
          },
          {
            "name": "year",
            "in": "query",
            "description": "The year of the filing.",
            "required": True,
            "schema": {
              "type": "integer"
            }
          },
          {
            "name": "quarter",
            "in": "query",
            "description": "The quarter of the filing if 10-Q.",
            "required": False,
            "schema": {
              "type": "integer"
            }
          },
          {
            "name": "item",
            "in": "query",
            "description": "The item to get.",
            "required": False,
            "schema": {
              "type": "string",
              "enum": [
                "Item-1",
                "Item-1A",
                "Item-1B",
                "Item-2",
                "Item-3",
                "Item-4",
                "Item-5",
                "Item-6",
                "Item-7",
                "Item-7A",
                "Item-8",
                "Item-9",
                "Item-9A",
                "Item-9B",
                "Item-10",
                "Item-11",
                "Item-12",
                "Item-13",
                "Item-14",
                "Item-15",
                "Item-16"
              ]
            }
          }
        ],
        "responses": {
          "200": {
            "description": "SEC filing items response",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/FilingItemsResponse"
                }
              }
            }
          },
          "400": {
            "$ref": "#/components/responses/BadRequestError"
          },
          "401": {
            "$ref": "#/components/responses/UnauthorizedError"
          },
          "402": {
            "$ref": "#/components/responses/PaymentRequiredError"
          },
          "404": {
            "$ref": "#/components/responses/NotFoundError"
          }
        }
      }
    },
    "/financials/segmented-revenues": {
      "get": {
        "tags": ["Financial Statements"],
        "operationId": "getSegmentedRevenues",
        "summary": "Get segmented revenue data",
        "description": "Get detailed, segmented revenue data for a ticker.",
        "parameters": [
          {
            "name": "ticker",
            "in": "query",
            "description": "The ticker symbol.",
            "required": True,
            "schema": {
              "type": "string"
            }
          },
          {
            "name": "period",
            "in": "query",
            "description": "The date or time period to which the reported revenue data relates in ISO 8601 format (YYYY-MM-DD).",
            "required": True,
            "schema": {
              "type": "string",
              "enum": ["annual", "quarterly"]
            }
          },
          {
            "name": "limit",
            "in": "query",
            "description": "The maximum number of revenue statements to return.",
            "schema": {
              "type": "integer",
              "format": "int32"
            }
          },
          {
            "name": "cik",
            "in": "query",
            "description": "The Central Index Key (CIK) of the company.",
            "required": False,
            "schema": {
              "type": "string"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "Segmented revenue response",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/SegmentedRevenuesResponse"
                }
              }
            }
          },
          "400": {
            "$ref": "#/components/responses/BadRequestError"
          },
          "401": {
            "$ref": "#/components/responses/UnauthorizedError"
          },
          "402": {
            "$ref": "#/components/responses/PaymentRequiredError"
          },
          "404": {
            "$ref": "#/components/responses/NotFoundError"
          }
        }
      }
    },
    "/financials/income-statements": {
      "get": {
        "tags": ["Financial Statements"],
        "operationId": "getIncomeStatements",
        "summary": "Get income statements",
        "description": "Get income statements for a ticker.",
        "parameters": [
          {
            "name": "ticker",
            "in": "query",
            "description": "The ticker symbol.",
            "required": True,
            "schema": {
              "type": "string"
            }
          },
          {
            "name": "period",
            "in": "query",
            "description": "The time period of the income statements.",
            "required": True,
            "schema": {
              "type": "string",
              "enum": ["annual", "quarterly", "ttm"]
            }
          },
          {
            "name": "limit",
            "in": "query",
            "description": "The maximum number of income statements to return.",
            "schema": {
              "type": "integer",
              "format": "int32"
            }
          },
          {
            "name": "cik",
            "in": "query",
            "description": "The Central Index Key (CIK) of the company.",
            "required": False,
            "schema": {
              "type": "string"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "Income statements response",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/IncomeStatementResponse"
                }
              }
            }
          },
          "400": {
            "$ref": "#/components/responses/BadRequestError"
          },
          "401": {
            "$ref": "#/components/responses/UnauthorizedError"
          },
          "402": {
            "$ref": "#/components/responses/PaymentRequiredError"
          },
          "404": {
            "$ref": "#/components/responses/NotFoundError"
          }
        }
      }
    },
    "/financials/balance-sheets": {
      "get": {
        "tags": ["Financial Statements"],
        "operationId": "getBalanceSheets",
        "summary": "Get balance sheets",
        "description": "Get balance sheets for a ticker.",
        "parameters": [
          {
            "name": "ticker",
            "in": "query",
            "description": "The ticker symbol.",
            "required": True,
            "schema": {
              "type": "string"
            }
          },
          {
            "name": "period",
            "in": "query",
            "description": "The time period of the balance sheets.",
            "required": True,
            "schema": {
              "type": "string",
              "enum": ["annual", "quarterly", "ttm"]
            }
          },
          {
            "name": "limit",
            "in": "query",
            "description": "The maximum number of balance sheets to return",
            "schema": {
              "type": "integer",
              "format": "int32"
            }
          },
          {
            "name": "cik",
            "in": "query",
            "description": "The Central Index Key (CIK) of the company.",
            "required": False,
            "schema": {
              "type": "string"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "Balance sheets response",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/BalanceSheetResponse"
                }
              }
            }
          },
          "400": {
            "$ref": "#/components/responses/BadRequestError"
          },
          "401": {
            "$ref": "#/components/responses/UnauthorizedError"
          },
          "402": {
            "$ref": "#/components/responses/PaymentRequiredError"
          },
          "404": {
            "$ref": "#/components/responses/NotFoundError"
          }
        }
      }
    },
    "/financials/cash-flow-statements": {
      "get": {
        "tags": ["Financial Statements"],
        "operationId": "getCashFlowStatements",
        "summary": "Get cash flow statements",
        "description": "Get cash flow statements for a ticker.",
        "parameters": [
          {
            "name": "ticker",
            "in": "query",
            "description": "The ticker symbol.",
            "required": True,
            "schema": {
              "type": "string"
            }
          },
          {
            "name": "period",
            "in": "query",
            "description": "The time period of the cash flow statements.",
            "required": True,
            "schema": {
              "type": "string",
              "enum": ["annual", "quarterly", "ttm"]
            }
          },
          {
            "name": "limit",
            "in": "query",
            "description": "The maximum number of cash flow statements to return.",
            "schema": {
              "type": "integer",
              "format": "int32"
            }
          },
          {
            "name": "cik",
            "in": "query",
            "description": "The Central Index Key (CIK) of the company.",
            "required": False,
            "schema": {
              "type": "string"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "Cash flow statements response",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/CashFlowStatementResponse"
                }
              }
            }
          },
          "400": {
            "$ref": "#/components/responses/BadRequestError"
          },
          "401": {
            "$ref": "#/components/responses/UnauthorizedError"
          },
          "402": {
            "$ref": "#/components/responses/PaymentRequiredError"
          },
          "404": {
            "$ref": "#/components/responses/NotFoundError"
          }
        }
      }
    },
    "/earnings/press-releases": {
      "get": {
        "tags": ["Earnings"],
        "operationId": "getEarningsPressReleases",
        "summary": "Get earnings press releases",
        "description": "Get earnings press releases for a ticker.",
        "parameters": [
          {
            "name": "ticker",
            "in": "query",
            "description": "The ticker symbol.",
            "required": True,
            "schema": {
              "type": "string"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "Earnings press releases response",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/PressReleasesResponse"
                }
              }
            }
          },
          "400": {
            "$ref": "#/components/responses/BadRequestError"
          },
          "401": {
            "$ref": "#/components/responses/UnauthorizedError"
          },
          "402": {
            "$ref": "#/components/responses/PaymentRequiredError"
          },
          "404": {
            "$ref": "#/components/responses/NotFoundError"
          }
        }
      }
    },
    "/prices/snapshot": {
      "get": {
        "tags": ["Market Data"],
        "operationId": "getPriceSnapshot",
        "summary": "Get price snapshot",
        "description": "Get the real-time price snapshot for a ticker.",
        "parameters": [
          {
            "name": "ticker",
            "in": "query",
            "description": "The ticker symbol.",
            "required": True,
            "schema": {
              "type": "string"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "Price snapshot response",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/PriceSnapshotResponse"
                }
              }
            }
          },
          "400": {
            "$ref": "#/components/responses/BadRequestError"
          },
          "401": {
            "$ref": "#/components/responses/UnauthorizedError"
          },
          "402": {
            "$ref": "#/components/responses/PaymentRequiredError"
          },
          "404": {
            "$ref": "#/components/responses/NotFoundError"
          }
        }
      }
    },
    "/crypto/prices/snapshot": {
      "get": {
        "tags": ["Crypto"],
        "operationId": "getCryptoPriceSnapshot",
        "summary": "Get crypto price snapshot",
        "description": "Get the real-time price snapshot for a cryptocurrency.",
        "parameters": [
          {
            "name": "ticker",
            "in": "query",
            "description": "The cryptocurrency ticker symbol.",
            "required": True,
            "schema": {
              "type": "string"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "Price snapshot response",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/CryptoPriceSnapshotResponse"
                }
              }
            }
          },
          "400": {
            "$ref": "#/components/responses/BadRequestError"
          },
          "401": {
            "$ref": "#/components/responses/UnauthorizedError"
          },
          "402": {
            "$ref": "#/components/responses/PaymentRequiredError"
          },
          "404": {
            "$ref": "#/components/responses/NotFoundError"
          }
        }
      }
    },
    "/financials": {
      "get": {
        "tags": ["Financial Statements"],
        "operationId": "getAllFinancialStatements",
        "summary": "Get all financial statements",
        "description": "Get all financial statements for a ticker.",
        "parameters": [
          {
            "name": "ticker",
            "in": "query",
            "description": "The ticker symbol.",
            "required": True,
            "schema": {
              "type": "string"
            }
          },
          {
            "name": "period",
            "in": "query",
            "description": "The time period of the financial statements.",
            "required": True,
            "schema": {
              "type": "string",
              "enum": ["annual", "quarterly", "ttm"]
            }
          },
          {
            "name": "limit",
            "in": "query",
            "description": "The maximum number of financial statements to return.",
            "schema": {
              "type": "integer",
              "format": "int32"
            }
          },
          {
            "name": "cik",
            "in": "query",
            "description": "The Central Index Key (CIK) of the company.",
            "required": False,
            "schema": {
              "type": "string"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "Financial statements response",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/FinancialsResponse"
                }
              }
            }
          },
          "400": {
            "$ref": "#/components/responses/BadRequestError"
          },
          "401": {
            "$ref": "#/components/responses/UnauthorizedError"
          },
          "402": {
            "$ref": "#/components/responses/PaymentRequiredError"
          },
          "404": {
            "$ref": "#/components/responses/NotFoundError"
          }
        }
      }
    },
    "/news": {
      "get": {
        "tags": ["News"],
        "operationId": "getNews",
        "summary": "Get real-time and historical news",
        "description": "Get real-time and historical news for a ticker.",
        "parameters": [
          {
            "name": "ticker",
            "in": "query",
            "description": "The ticker symbol.",
            "required": True,
            "schema": {
              "type": "string"
            }
          },
          {
            "name": "start_date",
            "in": "query",
            "description": "The start date for the news data (format: YYYY-MM-DD).",
            "required": False,
            "schema": {
              "type": "string",
              "format": "date"
            }
          },
          {
            "name": "end_date",
            "in": "query",
            "description": "The end date for the news data (format: YYYY-MM-DD).",
            "required": False,
            "schema": {
              "type": "string",
              "format": "date"
            }
          },
          {
            "name": "limit",
            "in": "query",
            "description": "The maximum number of news articles to return (default: 100, max: 100).",
            "required": False,
            "schema": {
              "type": "integer",
              "minimum": 1,
              "maximum": 100,
              "default": 100
            }
          }
        ],
        "responses": {
          "200": {
            "description": "News response",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/NewsResponse"
                }
              }
            }
          },
          "400": {
            "$ref": "#/components/responses/BadRequestError"
          },
          "401": {
            "$ref": "#/components/responses/UnauthorizedError"
          },
          "402": {
            "$ref": "#/components/responses/PaymentRequiredError"
          },
          "404": {
            "$ref": "#/components/responses/NotFoundError"
          }
        }
      }
    },
    "/prices": {
      "get": {
        "tags": ["Market Data"],
        "operationId": "getPrices",
        "summary": "Get historical price data",
        "description": "Get ranged price data for a ticker to power stock charts and analyze price movements.",
        "parameters": [
          {
            "name": "ticker",
            "in": "query",
            "description": "The ticker symbol.",
            "required": True,
            "schema": {
              "type": "string"
            }
          },
          {
            "name": "interval",
            "in": "query",
            "description": "The time interval for the price data.",
            "required": True,
            "schema": {
              "type": "string",
              "enum": ["second", "minute", "day", "week", "month", "year"]
            }
          },
          {
            "name": "interval_multiplier",
            "in": "query",
            "description": "The multiplier for the interval.",
            "required": True,
            "schema": {
              "type": "integer",
              "minimum": 1
            }
          },
          {
            "name": "start_date",
            "in": "query",
            "description": "The start date for the price data (format: YYYY-MM-DD).",
            "required": True,
            "schema": {
              "type": "string",
              "format": "date"
            }
          },
          {
            "name": "end_date",
            "in": "query",
            "description": "The end date for the price data (format: YYYY-MM-DD).",
            "required": True,
            "schema": {
              "type": "string",
              "format": "date"
            }
          },
          {
            "name": "limit",
            "in": "query",
            "description": "The maximum number of price records to return (default: 5000, max: 5000).",
            "required": False,
            "schema": {
              "type": "integer",
              "minimum": 1,
              "maximum": 5000,
              "default": 5000
            }
          }
        ],
        "responses": {
          "200": {
            "description": "Price data response",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/PricesResponse"
                }
              }
            }
          },
          "400": {
            "$ref": "#/components/responses/BadRequestError"
          },
          "401": {
            "$ref": "#/components/responses/UnauthorizedError"
          },
          "402": {
            "$ref": "#/components/responses/PaymentRequiredError"
          },
          "404": {
            "$ref": "#/components/responses/NotFoundError"
          }
        }
      }
    },
    "/crypto/prices": {
      "get": {
        "tags": ["Crypto"],
        "operationId": "getCryptoPrices",
        "summary": "Get historical crypto price data",
        "description": "Get ranged price data for a cryptocurrency to power price charts and analyze price movements.",
        "parameters": [
          {
            "name": "ticker",
            "in": "query",
            "description": "The cryptocurrency ticker symbol.",
            "required": True,
            "schema": {
              "type": "string"
            }
          },
          {
            "name": "interval",
            "in": "query",
            "description": "The time interval for the price data.",
            "required": True,
            "schema": {
              "type": "string",
              "enum": ["minute", "day", "week", "month", "year"]
            }
          },
          {
            "name": "interval_multiplier",
            "in": "query",
            "description": "The multiplier for the interval.",
            "required": True,
            "schema": {
              "type": "integer",
              "minimum": 1
            }
          },
          {
            "name": "start_date",
            "in": "query",
            "description": "The start date for the price data (format: YYYY-MM-DD).",
            "required": True,
            "schema": {
              "type": "string",
              "format": "date"
            }
          },
          {
            "name": "end_date",
            "in": "query",
            "description": "The end date for the price data (format: YYYY-MM-DD).",
            "required": True,
            "schema": {
              "type": "string",
              "format": "date"
            }
          },
          {
            "name": "limit",
            "in": "query",
            "description": "The maximum number of price records to return (default: 5000, max: 5000).",
            "required": False,
            "schema": {
              "type": "integer",
              "minimum": 1,
              "maximum": 5000,
              "default": 5000
            }
          }
        ],
        "responses": {
          "200": {
            "description": "Price data response",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/CryptoPricesResponse"
                }
              }
            }
          },
          "400": {
            "$ref": "#/components/responses/BadRequestError"
          },
          "401": {
            "$ref": "#/components/responses/UnauthorizedError"
          },
          "402": {
            "$ref": "#/components/responses/PaymentRequiredError"
          },
          "404": {
            "$ref": "#/components/responses/NotFoundError"
          }
        }
      }
    },
    "/options": {
      "get": {
        "tags": ["Market Data"],
        "operationId": "getOptionPrices",
        "summary": "Get historical option price data",
        "description": "Get ranged option price data for a ticker to power option charts and analyze option price movements.",
        "parameters": [
          {
            "name": "ticker",
            "in": "query",
            "description": "The option ticker symbol.",
            "required": True,
            "schema": {
              "type": "string"
            }
          },
          {
            "name": "interval",
            "in": "query",
            "description": "The time interval for the option price data.",
            "required": True,
            "schema": {
              "type": "string",
              "enum": ["second", "minute", "day", "week", "month", "year"]
            }
          },
          {
            "name": "interval_multiplier",
            "in": "query",
            "description": "The multiplier for the interval.",
            "required": True,
            "schema": {
              "type": "integer",
              "minimum": 1
            }
          },
          {
            "name": "start_date",
            "in": "query",
            "description": "The start date for the option price data (format: YYYY-MM-DD).",
            "required": True,
            "schema": {
              "type": "string",
              "format": "date"
            }
          },
          {
            "name": "end_date",
            "in": "query",
            "description": "The end date for the option price data (format: YYYY-MM-DD).",
            "required": True,
            "schema": {
              "type": "string",
              "format": "date"
            }
          },
          {
            "name": "limit",
            "in": "query",
            "description": "The maximum number of option price records to return (default: 5000, max: 5000).",
            "required": False,
            "schema": {
              "type": "integer",
              "minimum": 1,
              "maximum": 5000,
              "default": 5000
            }
          }
        ],
        "responses": {
          "200": {
            "description": "Option price data response",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/OptionPricesResponse"
                }
              }
            }
          },
          "400": {
            "$ref": "#/components/responses/BadRequestError"
          },
          "401": {
            "$ref": "#/components/responses/UnauthorizedError"
          },
          "402": {
            "$ref": "#/components/responses/PaymentRequiredError"
          },
          "404": {
            "$ref": "#/components/responses/NotFoundError"
          }
        }
      }
    },
    "/options/chain": {
      "get": {
        "tags": ["Options"],
        "operationId": "getOptionsChain",
        "summary": "Get options chain data",
        "description": "Get real-time options chain data for actively traded equities.",
        "parameters": [
          {
            "name": "ticker",
            "in": "query",
            "description": "The ticker symbol of the company.",
            "required": True,
            "schema": {
              "type": "string"
            }
          },
          {
            "name": "strike_price",
            "in": "query",
            "description": "The strike price of the options contract.",
            "required": False,
            "schema": {
              "type": "number"
            }
          },
          {
            "name": "option_type",
            "in": "query",
            "description": "The type of option contract (call or put).",
            "required": False,
            "schema": {
              "type": "string",
              "enum": ["call", "put"]
            }
          },
          {
            "name": "expiration_date",
            "in": "query",
            "description": "The expiration date of the options contract (YYYY-MM-DD).",
            "required": False,
            "schema": {
              "type": "string",
              "format": "date"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "Options chain response",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/OptionsChainResponse"
                }
              }
            }
          },
          "400": {
            "$ref": "#/components/responses/BadRequestError"
          },
          "401": {
            "$ref": "#/components/responses/UnauthorizedError"
          },
          "402": {
            "$ref": "#/components/responses/PaymentRequiredError"
          },
          "404": {
            "$ref": "#/components/responses/NotFoundError"
          }
        }
      }
    },
    "/financial-metrics": {
      "get": {
        "tags": ["Financial Metrics"],
        "operationId": "getFinancialMetrics",
        "summary": "Get financial metrics",
        "description": "Get financial metrics for a ticker, including valuation, profitability, efficiency, liquidity, leverage, growth, and per share metrics.",
        "parameters": [
          {
            "name": "ticker",
            "in": "query",
            "description": "The ticker symbol of the company.",
            "required": True,
            "schema": {
              "type": "string"
            }
          },
          {
            "name": "period",
            "in": "query",
            "description": "The time period for the financial data.",
            "required": True,
            "schema": {
              "type": "string",
              "enum": ["annual", "quarterly", "ttm"]
            }
          },
          {
            "name": "limit",
            "in": "query",
            "description": "The maximum number of results to return.",
            "required": False,
            "schema": {
              "type": "integer"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "The historical financial metrics and ratios for a ticker",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/FinancialMetricsResponse"
                }
              }
            }
          },
          "400": {
            "$ref": "#/components/responses/BadRequestError"
          },
          "401": {
            "$ref": "#/components/responses/UnauthorizedError"
          },
          "402": {
            "$ref": "#/components/responses/PaymentRequiredError"
          },
          "404": {
            "$ref": "#/components/responses/NotFoundError"
          }
        }
      }
    },
    "/financial-metrics/snapshot": {
      "get": {
        "tags": ["Financial Metrics"],
        "operationId": "getFinancialMetricsSnapshot",
        "summary": "Get financial metrics snapshot",
        "description": "Get a real-time snapshot of key financial metrics and ratios for a ticker, including valuation, profitability, efficiency, liquidity, leverage, growth, and per share metrics.",
        "parameters": [
          {
            "name": "ticker",
            "in": "query",
            "description": "The ticker symbol of the company.",
            "required": True,
            "schema": {
              "type": "string"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "The current financial metrics snapshot for a ticker",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/FinancialMetricsResponse"
                }
              }
            }
          },
          "400": {
            "$ref": "#/components/responses/BadRequestError"
          },
          "401": {
            "$ref": "#/components/responses/UnauthorizedError"
          },
          "402": {
            "$ref": "#/components/responses/PaymentRequiredError"
          },
          "404": {
            "$ref": "#/components/responses/NotFoundError"
          }
        }
      }
    }
  },
  "components": {
    "securitySchemes": {
      "X-API-KEY": {
        "type": "apiKey",
        "name": "X-API-KEY",
        "description": "API key for authentication.",
        "in": "header"
      }
    },
    "schemas": {
      "SearchFiltersRequest": {
        "type": "object",
        "required": ["filters"],
        "properties": {
          "period": {
            "type": "string",
            "enum": ["annual", "quarterly", "ttm"],
            "default": "ttm",
            "description": "The time period for the financial data."
          },
          "limit": {
            "type": "integer",
            "minimum": 1,
            "maximum": 100,
            "default": 100,
            "description": "The maximum number of results to return."
          },
          "order_by": {
            "type": "string",
            "enum": ["ticker", "-ticker", "report_period", "-report_period"],
            "default": "ticker",
            "description": "The field to order the results by.  Use -field to order in descending order."
          },
          "currency": {
            "type": "string",
            "enum": ["USD", "EUR", "GBP", "JPY", "CHF", "AUD", "CAD", "SEK"],
            "description": "The currency of the financial data."
          },
          "historical": {
            "type": "boolean",
            "default": False,
            "description": "Whether to return historical financial data."
          },
          "filters": {
            "type": "array",
            "items": {
              "type": "object",
              "required": ["field", "operator", "value"],
              "properties": {
                "field": {
                  "type": "string",
                  "description": "The criteria to filter on.  For financial metric fields, use 'gt', 'lt', 'gte', 'lte', 'eq' operators.  For 'ticker' and 'cik' fields, use the 'in' operator to filter against multiple values."
                },
                "operator": {
                  "type": "string",
                  "enum": ["gt", "lt", "gte", "lte", "eq", "in"],
                  "description": "The comparison operator. The 'in' operator can only be used with a field value of 'ticker' or 'cik' and lets you filter against multiple values."
                },
                "value": {
                  "oneOf": [
                    {
                      "type": "number",
                      "description": "The value to compare against for single-value operators (gt, lt, gte, lte, eq)"
                    },
                    {
                      "type": "array",
                      "items": {
                        "type": "string"
                      },
                      "description": "Array of ticker or cik values to compare against when using the 'in' operator"
                    }
                  ]
                }
              }
            },
            "minItems": 1,
            "description": "An array of filter objects to apply to the search."
          }
        }
      },
      "SearchLineItemsRequest": {
        "type": "object",
        "required": ["line_items", "tickers"],
        "properties": {
          "line_items": {
            "type": "array",
            "items": {
              "type": "string",
              "description": "The financial metric to search for."
            },
            "minItems": 1,
            "description": "An array of line items to apply to the search."
          },
          "tickers": {
            "type": "array",
            "items": {
              "type": "string",
              "description": "The tickers to search for."
            },
            "minItems": 1,
            "description": "An array of tickers to apply to the search."
          },
          "period": {
            "type": "string",
            "enum": ["annual", "quarterly", "ttm"],
            "default": "ttm",
            "description": "The time period for the financial data."
          },
          "limit": {
            "type": "integer",
            "minimum": 1,
            "default": 1,
            "description": "The maximum number of results to return."
          }
        }
      },
      "FinancialsSearchResponse": {
        "type": "object",
        "properties": {
          "search_results": {
            "type": "array",
            "items": {
              "type": "object",
              "properties": {
                "ticker": {
                  "type": "string",
                  "description": "The ticker symbol of the company."
                },
                "report_period": {
                  "type": "string",
                  "format": "date",
                  "description": "The reporting period of the financial data."
                },
                "period": {
                  "type": "string",
                  "enum": ["annual", "quarterly", "ttm"],
                  "description": "The time period of the financial data."
                },
                "currency": {
                  "type": "string",
                  "description": "The currency of the financial data."
                }
              },
              "additionalProperties": {
                "type": "string",
                "description": "Additional financial metrics based on the search criteria."
              }
            }
          }
        }
      },
      "ErrorResponse": {
        "type": "object",
        "properties": {
          "error": {
            "type": "string",
            "description": "A short error message."
          },
          "message": {
            "type": "string",
            "description": "A more detailed error message."
          }
        }
      },
      "InsiderTradesResponse": {
        "type": "object",
        "properties": {
          "insider_trades": {
            "type": "array",
            "items": {
              "$ref": "#/components/schemas/InsiderTrade"
            }
          }
        }
      },
      "InstitutionalOwnershipResponse": {
        "type": "object",
        "properties": {
          "institutional-ownership": {
            "type": "array",
            "items": {
              "$ref": "#/components/schemas/InstitutionalOwnership"
            }
          }
        }
      },
      "FinancialsResponse": {
        "type": "object",
        "properties": {
          "financials": {
            "type": "object",
            "properties": {
              "income_statements": {
                "type": "array",
                "items": {
                  "$ref": "#/components/schemas/IncomeStatement"
                }
              },
              "balance_sheets": {
                "type": "array",
                "items": {
                  "$ref": "#/components/schemas/BalanceSheet"
                }
              },
              "cash_flow_statements": {
                "type": "array",
                "items": {
                  "$ref": "#/components/schemas/CashFlowStatement"
                }
              }
            }
          }
        }
      },
      "SegmentedRevenuesResponse": {
        "type": "object",
        "properties": {
          "segmented_revenues": {
            "type": "array",
            "items": {
              "$ref": "#/components/schemas/SegmentedRevenues"
            }
          }
        }
      },
      "IncomeStatementResponse": {
        "type": "object",
        "properties": {
          "income_statements": {
            "type": "array",
            "items": {
              "$ref": "#/components/schemas/IncomeStatement"
            }
          }
        }
      },
      "BalanceSheetResponse": {
        "type": "object",
        "properties": {
          "balance_sheets": {
            "type": "array",
            "items": {
              "$ref": "#/components/schemas/BalanceSheet"
            }
          }
        }
      },
      "CashFlowStatementResponse": {
        "type": "object",
        "properties": {
          "cash_flow_statements": {
            "type": "array",
            "items": {
              "$ref": "#/components/schemas/CashFlowStatement"
            }
          }
        }
      },
      "CompanyFactsResponse": {
        "type": "object",
        "properties": {
          "company_facts": {
            "$ref": "#/components/schemas/CompanyFacts"
          }
        }
      },
      "FilingsResponse": {
        "type": "object",
        "properties": {
          "filings": {
            "type": "array",
            "items": {
              "$ref": "#/components/schemas/Filing"
            }
          }
        }
      },
      "FilingItemsResponse": {
        "type": "object",
        "properties": {
          "ticker": {
            "type": "string",
            "description": "The ticker symbol of the company."
          },
          "cik": {
            "type": "string",
            "description": "The Central Index Key (CIK) of the company."
          },
          "filing_type": {
            "type": "string",
            "description": "The type of filing."
          },
          "accession_number": {
            "type": "string",
            "description": "The accession number of the filing."
          },
          "year": {
            "type": "integer",
            "description": "The year of the filing."
          },
          "quarter": {
            "type": "integer",
            "description": "The quarter of the filing."
          },
          "items": {
            "type": "array",
            "items": {
              "$ref": "#/components/schemas/FilingItem"
            }
          }
        }
      },
      "PressReleasesResponse": {
        "type": "object",
        "properties": {
          "press_releases": {
            "type": "array",
            "items": {
              "$ref": "#/components/schemas/PressRelease"
            }
          }
        }
      },
      "PriceSnapshotResponse": {
        "type": "object",
        "properties": {
          "snapshot": {
            "$ref": "#/components/schemas/PriceSnapshot"
          }
        }
      },
      "CryptoPriceSnapshotResponse": {
        "type": "object",
        "properties": {
          "snapshot": {
            "$ref": "#/components/schemas/CryptoPriceSnapshot"
          }
        }
      },
      "NewsResponse": {
        "type": "object",
        "properties": {
          "news": {
            "type": "array",
            "items": {
              "$ref": "#/components/schemas/News"
            }
          }
        }
      },
      "PricesResponse": {
        "type": "object",
        "properties": {
          "prices": {
            "type": "array",
            "items": {
              "$ref": "#/components/schemas/Price"
            }
          },
          "next_page_url": {
            "type": "string",
            "description": "The URL to the next page of results."
          }
        }
      },
      "CryptoPricesResponse": {
        "type": "object",
        "properties": {
          "prices": {
            "type": "array",
            "items": {
              "$ref": "#/components/schemas/Price"
            }
          }
        }
      },
      "OptionPricesResponse": {
        "type": "object",
        "properties": {
          "prices": {
            "type": "array",
            "items": {
              "$ref": "#/components/schemas/OptionPrice"
            }
          }
        }
      },
      "InsiderTrade": {
        "type": "object",
        "properties": {
          "ticker": {
            "type": "string",
            "description": "The ticker symbol of the company."
          },
          "issuer": {
            "type": "string",
            "description": "The name of the issuing company."
          },
          "name": {
            "type": "string",
            "description": "The name of the insider."
          },
          "title": {
            "type": "string",
            "description": "The title of the insider."
          },
          "is_board_director": {
            "type": "boolean",
            "description": "Whether the insider is a board director."
          },
          "transaction_date": {
            "type": "string",
            "format": "date",
            "description": "The date of the transaction."
          },
          "transaction_shares": {
            "type": "number",
            "description": "The number of shares involved in the transaction."
          },
          "transaction_price_per_share": {
            "type": "number",
            "description": "The price per share in the transaction."
          },
          "transaction_value": {
            "type": "number",
            "description": "The total value of the transaction."
          },
          "shares_owned_before_transaction": {
            "type": "number",
            "description": "The number of shares owned before the transaction."
          },
          "shares_owned_after_transaction": {
            "type": "number",
            "description": "The number of shares owned after the transaction."
          },
          "security_title": {
            "type": "string",
            "description": "The title of the security involved in the transaction."
          },
          "filing_date": {
            "type": "string",
            "format": "date",
            "description": "The date the transaction was filed."
          }
        }
      },
      "InstitutionalOwnership": {
        "type": "object",
        "properties": {
          "ticker": {
            "type": "string",
            "description": "The ticker symbol, if queried by investor."
          },
          "investor": {
            "type": "string",
            "description": "The investor name, if queried by ticker."
          },
          "report_period": {
            "type": "string",
            "format": "date",
            "description": "The reporting period of the institutional ownership."
          },
          "price": {
            "type": "number",
            "description": "The estimated purchase price of the equity position."
          },
          "shares": {
            "type": "number",
            "description": "The number of shares held by the investment manager."
          },
          "market_value": {
            "type": "number",
            "description": "The market value of the equity position."
          }
        }
      },
      "SegmentedRevenues": {
        "type": "object",
        "properties": {
          "ticker": {
            "type": "string",
            "description": "The ticker symbol."
          },
          "report_period": {
            "type": "string",
            "format": "date",
            "description": "The reporting period of the revenue."
          },
          "period": {
            "type": "string",
            "enum": ["quarterly", "annual"],
            "description": "The time period of the revenue."
          },
          "items": {
            "type": "array",
            "description": "An array of revenue segments from SEC filings (10-Ks and 10-Qs) in XBRL format",
            "items": {
              "type": "object",
              "properties": {
                "name": {
                  "type": "string",
                  "description": "The name of the revenue segment."
                },
                "amount": {
                  "type": "number",
                  "description": "The numerical amount reported for the specified financial metric, expressed in the company's reporting currency; default is USD."
                },
                "end_period": {
                  "type": "string",
                  "format": "date",
                  "nullable": True,
                  "description": "The end period of the revenue segment.  Only provided for quarterly data."
                },
                "start_period": {
                  "type": "string",
                  "format": "date",
                  "nullable": True,
                  "description": "The start period of the revenue segment.  Only provided for quarterly data."
                },
                "segments": {
                  "type": "array",
                  "items": {
                    "type": "object",
                    "properties": {
                      "label": {
                        "type": "string",
                        "description": "The label for the revenue segment."
                      },
                      "type": {
                        "type": "string",
                        "description": "The type of revenue segment."
                      }
                    }
                  }
                }
              }
            }
          }
        }
      },
      "IncomeStatement": {
        "type": "object",
        "properties": {
          "ticker": {
            "type": "string",
            "description": "The ticker symbol."
          },
          "report_period": {
            "type": "string",
            "format": "date",
            "description": "The reporting period of the income statement."
          },
          "fiscal_period": {
            "type": "string",
            "description": "The fiscal period of the income statement."
          },
          "period": {
            "type": "string",
            "enum": ["quarterly", "ttm", "annual"],
            "description": "The time period of the income statement."
          },
          "currency": {
            "type": "string",
            "description": "The currency in which the financial data is reported."
          },
          "revenue": {
            "type": "number",
            "nullable": False,
            "description": "The total revenue of the company."
          },
          "cost_of_revenue": {
            "type": "number",
            "nullable": False,
            "description": "The cost of revenue of the company."
          },
          "gross_profit": {
            "type": "number",
            "nullable": False,
            "description": "The gross profit of the company."
          },
          "operating_expense": {
            "type": "number",
            "nullable": False,
            "description": "The operating expenses of the company."
          },
          "selling_general_and_administrative_expenses": {
            "type": "number",
            "nullable": False,
            "description": "The selling, general, and administrative expenses of the company."
          },
          "research_and_development": {
            "type": "number",
            "nullable": False,
            "description": "The research and development expenses of the company."
          },
          "operating_income": {
            "type": "number",
            "nullable": False,
            "description": "The operating income of the company."
          },
          "interest_expense": {
            "type": "number",
            "nullable": False,
            "description": "The interest expenses of the company."
          },
          "ebit": {
            "type": "number",
            "nullable": False,
            "description": "The earnings before interest and taxes of the company."
          },
          "income_tax_expense": {
            "type": "number",
            "nullable": False,
            "description": "The income tax expenses of the company."
          },
          "net_income_discontinued_operations": {
            "type": "number",
            "nullable": False,
            "description": "The net income from discontinued operations of the company."
          },
          "net_income_non_controlling_interests": {
            "type": "number",
            "nullable": False,
            "description": "The net income from non-controlling interests of the company."
          },
          "net_income": {
            "type": "number",
            "nullable": False,
            "description": "The net income of the company."
          },
          "net_income_common_stock": {
            "type": "number",
            "nullable": False,
            "description": "The net income available to common stockholders of the company."
          },
          "preferred_dividends_impact": {
            "type": "number",
            "nullable": False,
            "description": "The impact of preferred dividends on the net income of the company."
          },
          "consolidated_income": {
            "type": "number",
            "nullable": False,
            "description": "The consolidated income of the company."
          },
          "earnings_per_share": {
            "type": "number",
            "nullable": False,
            "description": "The earnings per share of the company."
          },
          "earnings_per_share_diluted": {
            "type": "number",
            "nullable": False,
            "description": "The diluted earnings per share of the company."
          },
          "dividends_per_common_share": {
            "type": "number",
            "nullable": False,
            "description": "The dividends per common share of the company."
          },
          "weighted_average_shares": {
            "type": "number",
            "nullable": False,
            "description": "The weighted average shares of the company."
          },
          "weighted_average_shares_diluted": {
            "type": "number",
            "nullable": False,
            "description": "The diluted weighted average shares of the company."
          }
        }
      },
      "BalanceSheet": {
        "type": "object",
        "properties": {
          "ticker": {
            "type": "string",
            "description": "The ticker symbol."
          },
          "report_period": {
            "type": "string",
            "format": "date",
            "description": "The reporting period of the balance sheet."
          },
          "fiscal_period": {
            "type": "string",
            "description": "The fiscal period of the balance sheet."
          },
          "period": {
            "type": "string",
            "enum": ["quarterly", "ttm", "annual"],
            "description": "The time period of the balance sheet."
          },
          "currency": {
            "type": "string",
            "description": "The currency in which the financial data is reported."
          },
          "total_assets": {
            "type": "number",
            "nullable": False,
            "description": "The total assets of the company."
          },
          "current_assets": {
            "type": "number",
            "nullable": False,
            "description": "The current assets of the company."
          },
          "cash_and_equivalents": {
            "type": "number",
            "nullable": False,
            "description": "The cash and equivalents of the company."
          },
          "inventory": {
            "type": "number",
            "nullable": False,
            "description": "The inventory of the company."
          },
          "current_investments": {
            "type": "number",
            "nullable": False,
            "description": "The current investments of the company."
          },
          "trade_and_non_trade_receivables": {
            "type": "number",
            "nullable": False,
            "description": "The trade and non-trade receivables of the company."
          },
          "non_current_assets": {
            "type": "number",
            "nullable": False,
            "description": "The non-current assets of the company."
          },
          "property_plant_and_equipment": {
            "type": "number",
            "nullable": False,
            "description": "The property, plant, and equipment of the company."
          },
          "goodwill_and_intangible_assets": {
            "type": "number",
            "nullable": False,
            "description": "The goodwill and intangible assets of the company."
          },
          "investments": {
            "type": "number",
            "nullable": False,
            "description": "The investments of the company."
          },
          "non_current_investments": {
            "type": "number",
            "nullable": False,
            "description": "The non-current investments of the company."
          },
          "outstanding_shares": {
            "type": "number",
            "nullable": False,
            "description": "The outstanding shares of the company."
          },
          "tax_assets": {
            "type": "number",
            "nullable": False,
            "description": "The tax assets of the company."
          },
          "total_liabilities": {
            "type": "number",
            "nullable": False,
            "description": "The total liabilities of the company."
          },
          "current_liabilities": {
            "type": "number",
            "nullable": False,
            "description": "The current liabilities of the company."
          },
          "current_debt": {
            "type": "number",
            "nullable": False,
            "description": "The current debt of the company."
          },
          "trade_and_non_trade_payables": {
            "type": "number",
            "nullable": False,
            "description": "The trade and non-trade payables of the company."
          },
          "deferred_revenue": {
            "type": "number",
            "nullable": False,
            "description": "The deferred revenue of the company."
          },
          "deposit_liabilities": {
            "type": "number",
            "nullable": False,
            "description": "The deposit liabilities of the company."
          },
          "non_current_liabilities": {
            "type": "number",
            "nullable": False,
            "description": "The non-current liabilities of the company."
          },
          "non_current_debt": {
            "type": "number",
            "nullable": False,
            "description": "The non-current debt of the company."
          },
          "tax_liabilities": {
            "type": "number",
            "nullable": False,
            "description": "The tax liabilities of the company."
          },
          "shareholders_equity": {
            "type": "number",
            "nullable": False,
            "description": "The shareholders' equity of the company."
          },
          "retained_earnings": {
            "type": "number",
            "nullable": False,
            "description": "The retained earnings of the company."
          },
          "accumulated_other_comprehensive_income": {
            "type": "number",
            "nullable": False,
            "description": "The accumulated other comprehensive income of the company."
          },
          "total_debt": {
            "type": "number",
            "nullable": False,
            "description": "The total debt of the company."
          }
        }
      },
      "CashFlowStatement": {
        "type": "object",
        "properties": {
          "ticker": {
            "type": "string",
            "description": "The ticker symbol."
          },
          "report_period": {
            "type": "string",
            "format": "date",
            "description": "The reporting period of the cash flow statement."
          },
          "fiscal_period": {
            "type": "string",
            "description": "The fiscal period of the cash flow statement."
          },
          "period": {
            "type": "string",
            "enum": ["quarterly", "ttm", "annual"],
            "description": "The time period of the cash flow statement."
          },
          "currency": {
            "type": "string",
            "description": "The currency in which the financial data is reported."
          },
          "net_income": {
            "type": "number",
            "nullable": False,
            "description": "The net income of the company."
          },
          "depreciation_and_amortization": {
            "type": "number",
            "nullable": False,
            "description": "The depreciation and amortization of the company."
          },
          "share_based_compensation": {
            "type": "number",
            "nullable": False,
            "description": "The share-based compensation of the company."
          },
          "net_cash_flow_from_operations": {
            "type": "number",
            "nullable": False,
            "description": "The net cash flow from operations of the company."
          },
          "capital_expenditure": {
            "type": "number",
            "nullable": False,
            "description": "The capital expenditure of the company."
          },
          "business_acquisitions_and_disposals": {
            "type": "number",
            "nullable": False,
            "description": "The business acquisitions and disposals of the company."
          },
          "investment_acquisitions_and_disposals": {
            "type": "number",
            "nullable": False,
            "description": "The investment acquisitions and disposals of the company."
          },
          "net_cash_flow_from_investing": {
            "type": "number",
            "nullable": False,
            "description": "The net cash flow from investing of the company."
          },
          "issuance_or_repayment_of_debt_securities": {
            "type": "number",
            "nullable": False,
            "description": "The issuance or repayment of debt securities of the company."
          },
          "issuance_or_purchase_of_equity_shares": {
            "type": "number",
            "nullable": False,
            "description": "The issuance or purchase of equity shares of the company."
          },
          "dividends_and_other_cash_distributions": {
            "type": "number",
            "nullable": False,
            "description": "The dividends and other cash distributions of the company."
          },
          "net_cash_flow_from_financing": {
            "type": "number",
            "nullable": False,
            "description": "The net cash flow from financing of the company."
          },
          "change_in_cash_and_equivalents": {
            "type": "number",
            "nullable": False,
            "description": "The change in cash and equivalents of the company."
          },
          "effect_of_exchange_rate_changes": {
            "type": "number",
            "nullable": False,
            "description": "The effect of exchange rate changes of the company."
          },
          "ending_cash_balance": {
            "type": "number",
            "nullable": False,
            "description": "The ending cash balance of the company."
          },
          "free_cash_flow": {
            "type": "number",
            "nullable": False,
            "description": "The free cash flow of the company."
          }
        }
      },
      "CompanyFacts": {
        "type": "object",
        "properties": {
          "ticker": {
            "type": "string",
            "description": "The ticker symbol of the company."
          },
          "name": {
            "type": "string",
            "description": "The name of the company."
          },
          "cik": {
            "type": "string",
            "description": "The Central Index Key (CIK) of the company."
          },
          "industry": {
            "type": "string",
            "description": "The industry of the company."
          },
          "sector": {
            "type": "string",
            "description": "The sector of the company."
          },
          "category": {
            "type": "string",
            "description": "The category of the company."
          },
          "exchange": {
            "type": "string",
            "description": "The exchange of the company."
          },
          "is_active": {
            "type": "boolean",
            "description": "Whether the company is currently active."
          },
          "listing_date": {
            "type": "string",
            "format": "date",
            "description": "The date the company was listed on the stock exchange."
          },
          "location": {
            "type": "string",
            "description": "The location of the company."
          },
          "market_cap": {
            "type": "number",
            "description": "The market capitalization of the company."
          },
          "number_of_employees": {
            "type": "number",
            "description": "The number of employees at the company."
          },
          "sec_filings_url": {
            "type": "string",
            "format": "uri",
            "description": "The URL of the company's SEC filings."
          },
          "sic_code": {
            "type": "string",
            "description": "The Standard Industrial Classification (SIC) code of the company."
          },
          "sic_industry": {
            "type": "string",
            "description": "The industry of the company based on the SIC code."
          },
          "sic_sector": {
            "type": "string",
            "description": "The sector of the company based on the SIC code."
          },
          "website_url": {
            "type": "string",
            "format": "uri",
            "description": "The URL of the company's website."
          },
          "weighted_average_shares": {
            "type": "number",
            "description": "The weighted average shares of the company."
          }
        }
      },
      "Filing": {
        "type": "object",
        "properties": {
          "cik": {
            "type": "integer",
            "description": "The Central Index Key (CIK) of the company."
          },
          "accession_number": {
            "type": "string",
            "description": "The accession number of the filing."
          },
          "filing_type": {
            "type": "string",
            "description": "The type of the SEC filing (e.g., 10-Q, 8-K)."
          },
          "report_date": {
            "type": "string",
            "format": "date",
            "description": "The date of the report."
          },
          "ticker": {
            "type": "string",
            "description": "The ticker symbol."
          },
          "url": {
            "type": "string",
            "format": "uri",
            "description": "The URL of the SEC filing."
          }
        }
      },
      "FilingItem": {
        "type": "object",
        "properties": {
          "number": {
            "type": "string",
            "description": "The item number."
          },
          "name": {
            "type": "string",
            "description": "The item name."
          },
          "text": {
            "type": "string",
            "description": "The item text."
          }
        }
      },
      "PressRelease": {
        "type": "object",
        "properties": {
          "ticker": {
            "type": "string",
            "description": "The ticker symbol of the company."
          },
          "title": {
            "type": "string",
            "description": "The title of the press release."
          },
          "url": {
            "type": "string",
            "format": "uri",
            "description": "The URL of the press release."
          },
          "date": {
            "type": "string",
            "format": "date",
            "description": "The date the press release was published."
          },
          "text": {
            "type": "string",
            "description": "The full text of the press release."
          }
        }
      },
      "PriceSnapshot": {
        "type": "object",
        "properties": {
          "price": {
            "type": "number",
            "description": "The current price of the stock."
          },
          "ticker": {
            "type": "string",
            "description": "The ticker symbol."
          },
          "day_change": {
            "type": "number",
            "description": "The price change since the previous trading day's close."
          },
          "day_change_percent": {
            "type": "number",
            "description": "The percentage price change since the previous trading day's close."
          },
          "market_cap": {
            "type": "number",
            "description": "The market capitalization of the company."
          },
          "time": {
            "type": "string",
            "description": "The timestamp of the price snapshot in human-readable format in UTC."
          },
          "time_milliseconds": {
            "type": "number",
            "description": "The timestamp of the price snapshot in milliseconds since epoch."
          }
        }
      },
      "CryptoPriceSnapshot": {
        "type": "object",
        "properties": {
          "price": {
            "type": "number",
            "description": "The current price of the cryptocurrency."
          },
          "ticker": {
            "type": "string",
            "description": "The ticker symbol."
          },
          "day_change": {
            "type": "number",
            "description": "The price change over the last 24 hours."
          },
          "day_change_percent": {
            "type": "number",
            "description": "The percentage price change over the last 24 hours."
          },
          "time": {
            "type": "string",
            "description": "The timestamp of the price snapshot in human-readable format in UTC."
          }
        }
      },
      "News": {
        "type": "object",
        "properties": {
          "ticker": {
            "type": "string",
            "description": "The ticker symbol."
          },
          "title": {
            "type": "string",
            "description": "The title of the news article."
          },
          "author": {
            "type": "string",
            "description": "The author of the news article."
          },
          "source": {
            "type": "string",
            "description": "The source of the news article."
          },
          "date": {
            "type": "string",
            "format": "date",
            "description": "The date the news article was published."
          },
          "url": {
            "type": "string",
            "format": "uri",
            "description": "The URL of the news article."
          },
          "sentiment": {
            "type": "string",
            "description": "The sentiment of the news article."
          }
        }
      },
      "Price": {
        "type": "object",
        "properties": {
          "open": {
            "type": "number",
            "description": "The open price of the ticker in the given time period."
          },
          "close": {
            "type": "number",
            "description": "The close price of the ticker in the given time period."
          },
          "high": {
            "type": "number",
            "description": "The high price of the ticker in the given time period."
          },
          "low": {
            "type": "number",
            "description": "The low price of the ticker in the given time period."
          },
          "volume": {
            "type": "integer",
            "format": "number",
            "description": "The volume of the ticker in the given time period."
          },
          "time": {
            "type": "string",
            "description": "The human-readable time format of the price in UTC."
          },
          "time_milliseconds": {
            "type": "number",
            "description": "The timestamp of the price in milliseconds since epoch."
          }
        }
      },
      "OptionPrice": {
        "type": "object",
        "properties": {
          "open": {
            "type": "number",
            "description": "The open price of the option in the given time period."
          },
          "close": {
            "type": "number",
            "description": "The close price of the option in the given time period."
          },
          "high": {
            "type": "number",
            "description": "The high price of the option in the given time period."
          },
          "low": {
            "type": "number",
            "description": "The low price of the option in the given time period."
          },
          "volume": {
            "type": "integer",
            "format": "number",
            "description": "The volume of the option in the given time period."
          },
          "time": {
            "type": "string",
            "description": "The human-readable time format of the price in UTC."
          }
        }
      },
      "OptionsChainResponse": {
        "type": "object",
        "properties": {
          "options_chain": {
            "type": "array",
            "items": {
              "type": "object",
              "properties": {
                "ticker": {
                  "type": "string",
                  "description": "The option contract identifier."
                },
                "type": {
                  "type": "string",
                  "enum": ["Call", "Put"],
                  "description": "The type of option contract."
                },
                "strike_price": {
                  "type": "number",
                  "description": "The strike price of the option contract."
                },
                "expiration_date": {
                  "type": "string",
                  "format": "date",
                  "description": "The expiration date of the option contract."
                },
                "shares_per_contract": {
                  "type": "integer",
                  "description": "The number of shares per contract."
                },
                "volume": {
                  "type": "integer",
                  "description": "The trading volume of the option contract."
                },
                "open_interest": {
                  "type": "integer",
                  "description": "The number of open contracts."
                },
                "bid_price": {
                  "type": "number",
                  "description": "The highest price a buyer is willing to pay."
                },
                "bid_size": {
                  "type": "integer",
                  "description": "The quantity of contracts at the bid price."
                },
                "ask_price": {
                  "type": "number",
                  "description": "The lowest price a seller is willing to accept."
                },
                "ask_size": {
                  "type": "integer",
                  "description": "The quantity of contracts at the ask price."
                },
                "last_trade_price": {
                  "type": "number",
                  "description": "The price of the last executed trade."
                },
                "last_trade_size": {
                  "type": "integer",
                  "description": "The size of the last executed trade."
                },
                "last_trade_time": {
                  "type": "string",
                  "description": "The time of the last trade in human-readable format in UTC."
                }
              }
            }
          }
        }
      },
      "FinancialMetricsResponse": {
        "type": "object",
        "properties": {
          "ticker": {
            "type": "string",
            "description": "The ticker symbol of the company."
          },
          "market_cap": {
            "type": "number",
            "description": "The market capitalization of the company."
          },
          "enterprise_value": {
            "type": "number",
            "description": "The total value of the company (market cap + debt - cash)."
          },
          "price_to_earnings_ratio": {
            "type": "number",
            "description": "Price to earnings ratio."
          },
          "price_to_book_ratio": {
            "type": "number",
            "description": "Price to book ratio."
          },
          "price_to_sales_ratio": {
            "type": "number",
            "description": "Price to sales ratio."
          },
          "enterprise_value_to_ebitda_ratio": {
            "type": "number",
            "description": "Enterprise value to EBITDA ratio."
          },
          "enterprise_value_to_revenue_ratio": {
            "type": "number",
            "description": "Enterprise value to revenue ratio."
          },
          "free_cash_flow_yield": {
            "type": "number",
            "description": "Free cash flow yield."
          },
          "peg_ratio": {
            "type": "number",
            "description": "Price to earnings growth ratio."
          },
          "gross_margin": {
            "type": "number",
            "description": "Gross profit as a percentage of revenue."
          },
          "operating_margin": {
            "type": "number",
            "description": "Operating income as a percentage of revenue."
          },
          "net_margin": {
            "type": "number",
            "description": "Net income as a percentage of revenue."
          },
          "return_on_equity": {
            "type": "number",
            "description": "Net income as a percentage of shareholders' equity."
          },
          "return_on_assets": {
            "type": "number",
            "description": "Net income as a percentage of total assets."
          },
          "return_on_invested_capital": {
            "type": "number",
            "description": "Net operating profit after taxes as a percentage of invested capital."
          },
          "asset_turnover": {
            "type": "number",
            "description": "Revenue divided by average total assets."
          },
          "inventory_turnover": {
            "type": "number",
            "description": "Cost of goods sold divided by average inventory."
          },
          "receivables_turnover": {
            "type": "number",
            "description": "Revenue divided by average accounts receivable."
          },
          "days_sales_outstanding": {
            "type": "number",
            "description": "Average accounts receivable divided by revenue over the period."
          },
          "operating_cycle": {
            "type": "number",
            "description": "Inventory turnover + receivables turnover."
          },
          "working_capital_turnover": {
            "type": "number",
            "description": "Revenue divided by average working capital."
          },
          "current_ratio": {
            "type": "number",
            "description": "Current assets divided by current liabilities."
          },
          "quick_ratio": {
            "type": "number",
            "description": "Quick assets divided by current liabilities."
          },
          "cash_ratio": {
            "type": "number",
            "description": "Cash and cash equivalents divided by current liabilities."
          },
          "operating_cash_flow_ratio": {
            "type": "number",
            "description": "Operating cash flow divided by current liabilities."
          },
          "debt_to_equity": {
            "type": "number",
            "description": "Total debt divided by shareholders' equity."
          },
          "debt_to_assets": {
            "type": "number",
            "description": "Total debt divided by total assets."
          },
          "interest_coverage": {
            "type": "number",
            "description": "EBIT divided by interest expense."
          },
          "revenue_growth": {
            "type": "number",
            "description": "Year-over-year growth in revenue."
          },
          "earnings_growth": {
            "type": "number",
            "description": "Year-over-year growth in earnings."
          },
          "book_value_growth": {
            "type": "number",
            "description": "Year-over-year growth in book value."
          },
          "earnings_per_share_growth": {
            "type": "number",
            "description": "Growth in earnings per share over the period."
          },
          "free_cash_flow_growth": {
            "type": "number",
            "description": "Growth in free cash flow over the period."
          },
          "operating_income_growth": {
            "type": "number",
            "description": "Growth in operating income over the period."
          },
          "ebitda_growth": {
            "type": "number",
            "description": "Growth in EBITDA over the period."
          },
          "payout_ratio": {
            "type": "number",
            "description": "Dividends paid as a percentage of net income."
          },
          "earnings_per_share": {
            "type": "number",
            "description": "Net income divided by weighted average shares outstanding."
          },
          "book_value_per_share": {
            "type": "number",
            "description": "Shareholders' equity divided by shares outstanding."
          },
          "free_cash_flow_per_share": {
            "type": "number",
            "description": "Free cash flow divided by shares outstanding."
          }
        }
      }
    },
    "responses": {
      "BadRequestError": {
        "description": "Bad request",
        "content": {
          "application/json": {
            "schema": {
              "$ref": "#/components/schemas/ErrorResponse"
            },
            "example": {
              "error": "Bad Request",
              "message": "Invalid request parameters"
            }
          }
        }
      },
      "UnauthorizedError": {
        "description": "Unauthorized",
        "content": {
          "application/json": {
            "schema": {
              "$ref": "#/components/schemas/ErrorResponse"
            },
            "example": {
              "error": "Unauthorized",
              "message": "Invalid API key provided"
            }
          }
        }
      },
      "NotFoundError": {
        "description": "The specified resource was not found",
        "content": {
          "application/json": {
            "schema": {
              "$ref": "#/components/schemas/ErrorResponse"
            },
            "example": {
              "error": "Not Found",
              "message": "Ticker XXXX not found"
            }
          }
        }
      },
      "PaymentRequiredError": {
        "description": "The request requires a paid subscription",
        "content": {
          "application/json": {
            "schema": {
              "$ref": "#/components/schemas/ErrorResponse"
            },
            "example": {
              "error": "Payment Required",
              "message": "This endpoint requires a paid subscription. Please upgrade your plan."
            }
          }
        }
      }
    }
  }
}

            },
        ],
    },
]
