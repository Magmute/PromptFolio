# PromptFolio

An AI-powered quantitative trading platform that uses only prompts as strategies without requiring code development. The system includes built-in AI agents migrated from [ai-hedge-fund](https://github.com/virattt/ai-hedge-fund) to automate investment analysis and portfolio management.

## 🚀 Features

- **Prompt-Based Trading**: Configure strategies using only prompts - no coding required
- **Built-in AI Agents**: Pre-configured trading agents migrated from ai-hedge-fund
- **Multi-Source Data Integration**: Support for various financial data providers and APIs
- **Real-Time Market Data**: Live stock price monitoring and portfolio tracking
- **Portfolio Management**: Create and manage multiple investment portfolios
- **Data Source Configuration**: Flexible API integration with custom headers and authentication
- **Interactive Dashboard**: Real-time visualization of portfolio performance and AI analysis results

## 🏗️ Architecture

This project is inspired by and builds upon concepts from [ai-hedge-fund](https://github.com/virattt/ai-hedge-fund), with system AI agents migrated from the original project and enhanced with modern UI/UX improvements.

### Tech Stack

- **Frontend**: Next.js 15 with React 18, TypeScript, Tailwind CSS, shadcn/ui
- **Backend**: Python with FastAPI, Motor (MongoDB driver), Pydantic
- **Database**: MongoDB
- **Financial Data**: yfinance library and custom API integrations

## 📋 Prerequisites

- **Node.js** (version 18 or higher)
- **Python** (version 3.13 or higher)
- **MongoDB** (running on `localhost:27017` or accessible via connection string)
- **UV**: Python package manager for faster dependency installation

## 🛠️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/magmute/PromptFolio.git
cd PromptFolio
```

### 2. Set Up MongoDB

**Option A: Local MongoDB Installation**

```bash
# macOS
brew install mongodb/brew/mongodb-community

# Start MongoDB service
brew services start mongodb/brew/mongodb-community
```

**Option B: Docker**

```bash
docker run --name mongodb -p 27017:27017 -d mongo
```

**Option C: MongoDB Atlas**

- Sign up for a free account at [MongoDB Atlas](https://www.mongodb.com/cloud/atlas)
- Create a cluster and get your connection string
- Set the `MONGODB_URI` environment variable

### 3. Install Python Dependencies

```bash
# Install UV (Python package manager)
curl -LsSsf https://astral.sh/uv/install.sh | sh

# Install project dependencies
uv sync
```

### 4. Install Frontend Dependencies

```bash
cd front
npm install
```

### 5. Environment Configuration

Create a `.env` file in the root directory:

```env
# MongoDB Configuration
MONGODB_URI=mongodb://localhost:27017/promptfolio
```

**Note**: The system does not use `FINANCIAL_DATASETS_API_KEY` environment variable. To use Financial Datasets API, you must configure the custom headers in the data source settings.

## 🚀 Getting Started

### 1. Start the Backend Server

```bash
# From the project root directory
source .venv/bin/activate
python3 src/main.py
```

The backend API will be available at `http://localhost:8055`

### 2. Start the Frontend Development Server

```bash
# From the front directory
cd front
npm run dev
```

The frontend will be available at `http://localhost:3000`

### 3. Access the Application

Open your browser and navigate to `http://localhost:3000`

## 📖 Usage Guide

The system comes with a pre-initialized example project, data source, and AI agents, making it ready to use out of the box. You can also create your own custom projects.

### Using the Default Project

The system automatically initializes with:

- **Example Project**: Pre-configured with basic settings
- **Data Source**: Financial Datasets API (requires API key setup)
- **AI Agents**: Built-in trading agents migrated from ai-hedge-fund
- **Sample Portfolio**: Example stocks to get started

**To use the default project, you need to configure the Financial Datasets API key:**

1. Navigate to **Data Sources** in the dashboard
2. Select the default Financial Datasets data source
3. Configure Custom Headers:
   - Add header: `X-API-KEY`
   - Value: Your API key from [Financial Datasets](https://financialdatasets.ai/)
4. Save the configuration

After setting up the API key, you can immediately start using the dashboard with the pre-configured AI agents and sample portfolio!

### Creating Your Own Project

1. **Create Project**: Click "New Project" and set up your basic project information
2. **Configure Data Sources**: Add financial data sources in the "Data Sources" section
3. **Add AI Agents**: Choose from built-in trading agents or create custom prompt-based strategies
4. **Create Portfolio**: Set up your investment portfolio with stocks to watch
5. **Run Analysis**: Execute AI-powered analysis on your portfolio using prompts

### Setting Up Financial Data Sources

#### Using Financial Datasets API

To use the Financial Datasets API (professional data), you must configure custom headers in the data source settings:

1. Navigate to **Data Sources** → **Add Data Source**
2. Choose the Financial Datasets template
3. Configure Custom Headers:
   - Add header: `X-API-KEY`
   - Value: Your API key from [Financial Datasets](https://financialdatasets.ai/)
4. Save the configuration

**Important**: The system does not use the `FINANCIAL_DATASETS_API_KEY` environment variable. You must set the custom headers in the data source configuration.

#### Using yfinance (Free Alternative)

The system is pre-configured to use [yfinance](https://pypi.org/project/yfinance/) for stock data. No additional configuration needed - it works out of the box.

## 🔧 Configuration

### Environment Variables

| Variable      | Description               | Default                                 |
| ------------- | ------------------------- | --------------------------------------- |
| `MONGODB_URI` | MongoDB connection string | `mongodb://localhost:27017/promptfolio` |

### Data Source Configuration

Each data source supports:

- **Base URL**: API endpoint
- **Authentication**: None, API Key, Bearer Token, Basic Auth, OAuth 2.0
- **Custom Headers**: Additional HTTP headers (required for Financial Datasets API)
- **Swagger JSON**: API documentation import

## 🤖 AI Agents

The system includes built-in AI trading agents migrated from [ai-hedge-fund](https://github.com/virattt/ai-hedge-fund):

- **Warren Buffett**: Value investing strategies
- **Peter Lynch**: Growth investing approach
- **Michael Burry**: Contrarian investment tactics
- **Rakesh Jhunjhunwala**: Indian market expertise
- **Sentiment Analysis**: Market sentiment evaluation

All agents use prompt-based strategies - no coding required. Configure agents in the **Agents** section of your project.

### Code Structure

```
PromptFolio/
├── src/                    # Backend Python code
│   ├── app/               # FastAPI application
│   ├── core/              # Core business logic
│   └── tools/             # Utility functions
├── front/                 # Next.js frontend
│   ├── components/        # React components
│   ├── app/               # Next.js pages
│   └── lib/               # Utilities and types
```

## 🔗 Data Sources

### Supported Providers

1. **Financial Datasets** - Professional financial data API
2. **yfinance** - Free Yahoo Finance data (default)
3. **Custom APIs** - Configure any REST API with custom headers

### Adding Custom Data Sources

1. Navigate to **Data Sources** → **Add Data Source**
2. Choose "Custom API" option
3. Configure:
   - Base URL
   - Authentication method
   - Required headers
   - Swagger JSON (optional)

## 📄 License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- AI agents migrated from [ai-hedge-fund](https://github.com/virattt/ai-hedge-fund)
- Built with [Next.js](https://nextjs.org/) for the frontend
- Powered by [FastAPI](https://fastapi.tiangolo.com/) for the backend

## 📞 Support

- **Issues**: [GitHub Issues](https://github.com/magmute/PromptFolio/issues)
- **Email**: magmute@gmail.com

---

**Built with ❤️ for the quantitative trading community**
