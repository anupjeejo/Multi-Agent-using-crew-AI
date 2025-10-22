from crewai import Crew

from tasks.analysis_task import get_stock_analysis
from tasks.trading_task import trade_decision
from agents.analyst_agent import analyst_agent
from agents.trader_agent import trader_agent