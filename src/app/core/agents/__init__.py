"""
Agents Initialization Module

This module contains all agent documents for MongoDB initialization.
Each agent document includes investment philosophy, analysis framework, and decision criteria.
"""

# Import all agent documents
from .damodaran import document as damodaran
from .warren_buffett import document as warren_buffett
from .peter_lynch import document as peter_lynch
from .bill_ackman import document as bill_ackman
from .ben_graham import document as ben_graham
from .charlie_munger import document as charlie_munger
from .phil_fisher import document as phil_fisher
from .cathie_wood import document as cathie_wood
from .stanley_druckenmiller import document as stanley_druckenmiller
from .michael_burry import document as michael_burry
from .mohnish_pabrai import document as mohnish_pabrai
from .rakesh_jhunjhunwala import document as rakesh_jhunjhunwala
from .fundamentals import document as fundamentals
from .technicals import document as technicals
from .growth_agent import document as growth_agent
from .risk_manager import document as risk_manager
from .sentiment import document as sentiment
from .news_sentiment import document as news_sentiment
from .valuation import document as valuation
from .portfolio_manager import document as portfolio_manager

# Export all agents in an array for MongoDB initialization
AGENTS = [
    damodaran,
    warren_buffett,
    peter_lynch,
    bill_ackman,
    ben_graham,
    charlie_munger,
    phil_fisher,
    cathie_wood,
    stanley_druckenmiller,
    michael_burry,
    mohnish_pabrai,
    rakesh_jhunjhunwala,
    fundamentals,
    technicals,
    growth_agent,
    risk_manager,
    sentiment,
    news_sentiment,
    valuation,
    portfolio_manager,
]

# Export the agents list for easy access
__all__ = ['AGENTS']