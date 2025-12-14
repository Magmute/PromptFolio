"""
Claude Code SDK integration for financial analysis.
Replaces the LangChain-based TaskAgent with Claude Code SDK.
"""

import asyncio
import json
import os
import time
import traceback
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional

from claude_agent_sdk import (
    AssistantMessage,
    ClaudeAgentOptions,
    ClaudeSDKClient,
    Message,
    TextBlock,
    ToolResultBlock,
    ToolUseBlock,
)
from claude_agent_sdk.types import McpHttpServerConfig

from app.core.config import settings
from app.models.models import AnalysisTaskExecutionStatus


class ClaudeAnalysisAgent:
    def _build_analysis_prompt(self, execution_context: Dict[str, Any]) -> str:
        """Build comprehensive analysis prompt for Claude"""

        # Extract context information
        execution_id = execution_context.get("execution_id", "unknown")
        tickers = execution_context.get("tickers", [])
        portfolio = execution_context.get("portfolio", {})
        prompt = execution_context.get("prompt", "")

        context_parts = [
            f"# Financial Analysis Task",
            f"",
            f"**Execution ID:** {execution_id}",
            f"**Tickers:** {', '.join(tickers) if tickers else 'All portfolio holdings'}",
            f"",
        ]

        if prompt:
            context_parts.extend(
                [
                    f"## User Analysis Request",
                    f"{prompt}",
                    f"",
                ]
            )

        if portfolio:
            context_parts.extend(
                [
                    f"## Portfolio Information",
                    f"```json",
                    json.dumps(portfolio, ensure_ascii=False, indent=2),
                    f"```",
                    f"",
                ]
            )

        # Add data source and tool usage instructions
        context_parts.extend(
            [
                f"## Data Analysis Instructions",
                f"",
                f"You have access to comprehensive financial data tools through MCP integration. Use these tools to:",
                f"",
                f"1. **Market Data Analysis** - Get real-time and historical price data",
                f"2. **Financial Metrics** - Access P/E ratios, EPS, revenue, debt metrics",
                f"3. **Company Information** - Retrieve company profiles, sectors, descriptions",
                f"4. **Market Sentiment** - Analyze news, sentiment, insider trading data",
                f"",
                f"## Analysis Process:",
                f"",
                f"1. **Data Discovery** - Use available MCP tools to find relevant financial data",
                f"2. **Comprehensive Analysis** - Analyze the data using your financial expertise",
                f"3. **Generate Recommendations** - Provide actionable investment insights",
                f"4. **Risk Assessment** - Include risk factors and considerations",
                f"",
                f"## Output Format:",
                f"",
                f"Provide your analysis in the following structured format:",
                f"",
                "```json",
                "{",
                '  "summary": "Brief executive summary of analysis",',
                '  "recommendations": [',
                "    {",
                '      "ticker": "SYMBOL",',
                '      "action": "buy|sell|hold",',
                '      "confidence": 0.0-1.0,',
                '      "reasoning": "Detailed reasoning for recommendation",',
                '      "target_price": null,',
                '      "time_horizon": "short|medium|long"',
                "    }",
                "  ],",
                '  "risk_factors": ["List of key risk factors"],',
                '  "market_outlook": "Overall market assessment",',
                '  "data_sources_used": ["List of data sources and tools utilized"],',
                '  "detailed_analysis": "Comprehensive analysis findings"',
                "}",
                "```",
                f"",
                f"Start by discovering what data tools are available, then proceed with your analysis.",
                f"Current time:"
                + datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC"),
            ]
        )

        return "\n".join(context_parts)

    async def execute_analysis(
        self,
        execution_context: Dict[str, Any],
        mcp_servers_config=None,
        progress_callback=None,
    ) -> Dict[str, Any]:
        execution_id = execution_context.get("execution_id", "")
        try:
            print(f"[ClaudeAnalysisAgent] Starting analysis execution: {execution_id}")

            analysis_prompt = self._build_analysis_prompt(execution_context)

            # Create runtime directory for this execution
            # Use current working directory + /runtime to avoid permission issues
            base_dir = os.getcwd()
            runtime_dir = os.path.join(base_dir, "runtime", execution_id)
            os.makedirs(runtime_dir, exist_ok=True)
            print(f"[ClaudeAnalysisAgent] Created runtime directory: {runtime_dir}")

            # Configure Claude Code SDK options
            options = ClaudeAgentOptions(
                mcp_servers=mcp_servers_config or {},
                permission_mode="bypassPermissions",
                cwd=runtime_dir,
                system_prompt={
                    "type": "preset",
                    "preset": "claude_code",
                    "append": (
                        "You are an expert financial analyst with deep knowledge of "
                        "equity markets, financial statement analysis, and investment strategies. "
                        "You have access to comprehensive financial data through MCP tools and should provide "
                        "data-driven, actionable investment recommendations.\n\n"
                        "Always gather real market data before providing recommendations and provide specific, "
                        "actionable advice with confidence levels and clear reasoning."
                    ),
                },
            )

            print(f"[ClaudeAnalysisAgent] Executing analysis with Claude Code SDK")

            analysis_result = ""
            tool_usage = []
            progress_updates = []
            update_counter = 0
            last_update_time = time.time()
            analysis_start_time = time.time()

            async with ClaudeSDKClient(options=options) as client:
                await client.query(analysis_prompt)
                print(
                    f"[ClaudeAnalysisAgent] Starting real-time response collection..."
                )

                async for message in client.receive_response():
                    if isinstance(message, AssistantMessage):
                        for block in message.content:
                            if isinstance(block, TextBlock):
                                new_content = block.text
                                analysis_result += new_content
                                current_time = time.time()

                                # Update progress with significant content or time intervals
                                if len(new_content) > 0 and (
                                    current_time - last_update_time > 2
                                    or len(new_content) > 100
                                ):
                                    progress_info = {
                                        "stage": "analyzing",
                                        "content_length": len(analysis_result),
                                        "recent_tools": (
                                            [t["tool"] for t in tool_usage[-5:]]
                                            if tool_usage
                                            else []
                                        ),
                                        "preview": (
                                            analysis_result[-300:]
                                            if len(analysis_result) > 300
                                            else analysis_result
                                        ),
                                        "timestamp": current_time,
                                        "elapsed_time": current_time
                                        - analysis_start_time,
                                    }
                                    progress_updates.append(progress_info)
                                    update_counter += 1
                                    last_update_time = current_time

                                    # Call progress callback if provided
                                    if progress_callback:
                                        await progress_callback(
                                            execution_id, progress_info
                                        )

                                    # Print progress for monitoring
                                    print(
                                        f"[ClaudeAnalysisAgent] Progress: {len(analysis_result)} chars, Update #{update_counter}"
                                    )

                            elif isinstance(block, ToolUseBlock):
                                tool_info = {
                                    "tool": block.name,
                                    "input": block.input,
                                    "timestamp": time.time(),
                                }
                                tool_usage.append(tool_info)

                                # Real-time update for tool usage
                                progress_info = {
                                    "stage": "tool_execution",
                                    "current_tool": block.name,
                                    "tools_used": len(tool_usage),
                                    "content_length": len(analysis_result),
                                    "timestamp": time.time(),
                                    "elapsed_time": time.time() - analysis_start_time,
                                }
                                progress_updates.append(progress_info)
                                update_counter += 1

                                # Call progress callback if provided
                                if progress_callback:
                                    await progress_callback(execution_id, progress_info)

                                print(
                                    f"[ClaudeAnalysisAgent] Using tool: {block.name} (Total: {len(tool_usage)} tools)"
                                )

                print(
                    f"[ClaudeAnalysisAgent] Analysis completed (length: {len(analysis_result)})"
                )
                print(f"[ClaudeAnalysisAgent] Total tools used: {len(tool_usage)}")
                print(
                    f"[ClaudeAnalysisAgent] Progress updates: {len(progress_updates)}"
                )

            # Process and structure the results
            decision_data = await self._process_analysis_result(
                analysis_result, execution_context
            )
            signals_data = self._extract_signals(decision_data, execution_context)

            # Final progress update
            final_progress = {
                "stage": "completed",
                "content_length": len(analysis_result),
                "tools_used": len(tool_usage),
                "timestamp": time.time(),
                "elapsed_time": time.time() - analysis_start_time,
                "decision_processed": True,
            }

            if progress_callback:
                await progress_callback(execution_id, final_progress)

            # Return structured results with progress tracking
            return {
                "status": "completed",
                "decision": decision_data,
                "signals": signals_data,
                "context": {
                    "tickers": execution_context.get("tickers", []),
                    "portfolio": execution_context.get("portfolio", {}),
                    "model_used": "claude-code-sdk",
                    "tools_used": [t["tool"] for t in tool_usage],
                    "mcp_available": mcp_servers_config,
                    "execution_time": time.time() - analysis_start_time,
                    "total_progress_updates": len(progress_updates),
                },
                "raw_response": analysis_result,
                "progress_updates": progress_updates,  # Include real-time progress data
                "tool_usage_details": tool_usage,
            }

        except Exception as e:
            error_traceback = traceback.format_exc()
            print(f"[ClaudeAnalysisAgent] Error in analysis execution: {str(e)}")
            print(f"[ClaudeAnalysisAgent] Traceback: {error_traceback}")

            # Error progress update
            error_progress = {
                "stage": "error",
                "error_message": str(e),
                "timestamp": time.time(),
            }

            if progress_callback:
                await progress_callback(execution_id, error_progress)

            return {
                "status": "failed",
                "error": str(e),
                "context": {
                    "error_type": type(e).__name__,
                    "traceback": error_traceback,
                    "model_used": "claude-code-sdk",
                },
            }

    async def _process_analysis_result(
        self, raw_result: str, execution_context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Process and structure the raw analysis result"""

        # Try to extract JSON from the result
        try:
            import re

            # Look for JSON code blocks
            json_match = re.search(r"```json\s*(\{.*?\})\s*```", raw_result, re.DOTALL)
            if json_match:
                json_data = json.loads(json_match.group(1))
                print(f"[ClaudeAnalysisAgent] JSON extracted from code block")
                return json_data

            # Look for JSON without code blocks
            json_match = re.search(r"\{.*\}", raw_result, re.DOTALL)
            if json_match:
                json_data = json.loads(json_match.group(0))
                print(f"[ClaudeAnalysisAgent] JSON extracted from raw text")
                return json_data

        except json.JSONDecodeError as e:
            print(f"[ClaudeAnalysisAgent] JSON parsing failed: {e}")

        # Fallback: structure the raw response
        tickers = execution_context.get("tickers", [])
        return {
            "summary": "Financial analysis completed using Claude Code SDK",
            "recommendations": (
                [
                    {
                        "ticker": tickers[0] if tickers else "MARKET",
                        "action": "hold",
                        "confidence": 0.5,
                        "reasoning": "Analysis completed - review raw response for detailed insights",
                        "target_price": None,
                        "time_horizon": "medium",
                    }
                ]
                if tickers
                else []
            ),
            "risk_factors": ["Market volatility", "Economic uncertainty"],
            "market_outlook": "Analysis completed - review detailed response",
            "data_sources_used": ["Claude Code SDK analysis"],
            "detailed_analysis": raw_result,
            "raw_response": raw_result,
        }

    def _extract_signals(
        self, decision_data: Dict[str, Any], execution_context: Dict[str, Any]
    ) -> List[Dict[str, Any]]:
        """Extract trading signals from decision data"""

        signals = []

        # Extract signals from recommendations
        recommendations = decision_data.get("recommendations", [])
        for rec in recommendations:
            ticker = rec.get("ticker", "UNKNOWN")
            action = rec.get("action", "hold")
            confidence = rec.get("confidence", 0.5)
            reasoning = rec.get("reasoning", "Analysis completed")

            # Map action to signal
            signal_map = {"buy": "buy", "sell": "sell", "hold": "hold"}
            signal = signal_map.get(action.lower(), "hold")

            signals.append(
                {
                    "ticker": ticker,
                    "signal": signal,
                    "confidence": confidence,
                    "reasoning": reasoning,
                    "timestamp": execution_context.get("execution_id", "unknown"),
                }
            )

        # Fallback: create default signal if no recommendations
        if not signals:
            tickers = execution_context.get("tickers", [])
            if tickers:
                signals.append(
                    {
                        "ticker": tickers[0],
                        "signal": "hold",
                        "confidence": 0.5,
                        "reasoning": "Analysis completed - review decision for details",
                        "timestamp": execution_context.get("execution_id", "unknown"),
                    }
                )

        return signals


async def execute_analysis_task_with_claude(execution_id: str):
    import app.api.crud as crud

    try:
        execution = await crud.get_analysis_task_execution_by_id(execution_id)
        await crud.update_analysis_task_execution(
            execution_id,
            {
                "status": AnalysisTaskExecutionStatus.running,
                "updated_at": int(time.time()),
            },
        )

        task = None
        if execution.task_id:
            task = await crud.get_analysis_task_by_id(execution.task_id)

        portfolio_snapshot = {}
        if execution.portfolio_id:
            portfolio = await crud.get_portfolio_by_id(execution.portfolio_id)
            if portfolio:
                positions_data = []
                if portfolio.positions:
                    for position in portfolio.positions:
                        positions_data.append(position.model_dump())

                portfolio_snapshot = {
                    "id": str(portfolio.id),
                    "name": portfolio.name,
                    "cash": portfolio.cash,
                    "positions": positions_data,
                    "margin_requirement": portfolio.margin_requirement,
                }

        # Build execution context
        execution_context = {
            "execution_id": execution_id,
            "tickers": execution.tickers or (task.tickers if task else []),
            "portfolio": portfolio_snapshot,
            "agent_ids": execution.agent_ids or (task.agent_ids if task else []),
            "project_id": execution.project_id or (task.project_id if task else None),
        }

        prompt = (
            execution.prompt
            or "Please analyze the provided financial data and generate investment recommendations."
        )

        # Handle agent prompts if no direct prompt provided
        if execution_context["agent_ids"]:
            agent_prompts = []
            for agent_id in execution_context["agent_ids"]:
                agent = await crud.get_agent_by_id(agent_id)
                if agent and agent.prompt:
                    agent_prompts.append(f"## Agent: {agent.name}\n{agent.prompt}")
            prompt += "\n\n".join(agent_prompts)

        execution_context["prompt"] = prompt

        mcp_servers_config = {}
        if execution and execution.data_source_ids:
            for i, data_source_id in enumerate(execution.data_source_ids):
                mcp_base_url = (
                    f"{settings.backend_base_url}/streamable/mcp/?id={data_source_id}"
                )
                mcp_http_config = McpHttpServerConfig(
                    type="http",
                    url=mcp_base_url,
                )
                # Create a unique server name for each data source
                server_name = f"financial_data_{i+1}"
                mcp_servers_config[server_name] = mcp_http_config

        claude_agent = ClaudeAnalysisAgent()

        async def progress_callback(exec_id: str, progress_info: Dict[str, Any]):
            """Update database with real-time progress"""
            try:
                # Prepare progress update data
                progress_update = {
                    "status": "running",
                    "updated_at": int(asyncio.get_event_loop().time()),
                    "context": {
                        "current_stage": progress_info.get("stage", "unknown"),
                        "content_length": progress_info.get("content_length", 0),
                        "tools_used": progress_info.get("tools_used", 0),
                        "elapsed_time": progress_info.get("elapsed_time", 0),
                        "recent_tools": progress_info.get("recent_tools", []),
                        "current_tool": progress_info.get("current_tool"),
                        "preview": (
                            progress_info.get("preview", "")[:500]
                            if progress_info.get("preview")
                            else ""
                        ),
                        "last_update": int(progress_info.get("timestamp", time.time())),
                    },
                }

                # Update execution with progress
                await crud.update_analysis_task_execution(exec_id, progress_update)
                print(
                    f"[execute_analysis_task_with_claude] Progress updated: {progress_info.get('stage')} ({progress_info.get('elapsed_time', 0):.1f}s)"
                )

            except Exception as e:
                print(
                    f"[execute_analysis_task_with_claude] Error updating progress: {e}"
                )
                # Don't fail the analysis if progress update fails

        # Execute analysis with real-time progress updates
        print(
            f"[execute_analysis_task_with_claude] Starting analysis with real-time updates"
        )
        result = await claude_agent.execute_analysis(
            execution_context, mcp_servers_config, progress_callback
        )

        print(
            f"[execute_analysis_task_with_claude] Analysis completed with status: {result['status']}"
        )

        # Final execution update with complete results
        update_data = {
            "status": result["status"],
            "updated_at": int(time.time()),
            "context": result.get("context", {}),
            "decision": result.get("decision", {}),
            "signals": result.get("signals", []),
        }

        # Add progress information to context
        if "progress_updates" in result:
            progress_summary = {
                "total_updates": len(result["progress_updates"]),
                "stages_completed": list(
                    set(p.get("stage") for p in result["progress_updates"])
                ),
                "final_content_length": result.get("context", {}).get(
                    "content_length", 0
                ),
                "total_tools_used": result.get("context", {}).get("tools_used", 0),
                "execution_time": result.get("context", {}).get("execution_time", 0),
            }
            update_data["context"]["progress_summary"] = progress_summary

        # Add error information if failed
        if result["status"] == "failed":
            update_data["context"].update(
                {
                    "error_message": result.get("error", "Unknown error"),
                    "error_type": result.get("context", {}).get(
                        "error_type", "Unknown"
                    ),
                }
            )

        await crud.update_analysis_task_execution(execution_id, update_data)
        print(
            f"[execute_analysis_task_with_claude] Final execution updated with results"
        )

    except Exception as e:
        error_traceback = traceback.format_exc()
        print(f"[execute_analysis_task_with_claude] Critical error: {str(e)}")
        print(f"[execute_analysis_task_with_claude] Traceback: {error_traceback}")

        # Update with critical error
        await crud.update_analysis_task_execution(
            execution_id,
            {
                "status": "failed",
                "context": {
                    "error_message": str(e),
                    "error_type": type(e).__name__,
                    "traceback": error_traceback,
                    "critical_error": True,
                },
                "updated_at": int(asyncio.get_event_loop().time()),
            },
        )
