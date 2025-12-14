export interface UserPublic {
  id: string;
  name?: string;
  email?: string;
  avatar?: string;
  phone?: string;
  bio?: string;
  first_name?: string;
  last_name?: string;
  country?: string;
  city_state?: string;
  postal_code?: string;
  tax_id?: string;
  facebook_url?: string;
  twitter_url?: string;
  linkedin_url?: string;
  instagram_url?: string;
}

export interface ProjectCreate {
  name: string;
  description?: string;
}

export interface ProjectUpdate {
  name?: string;
  description?: string;
}

export interface ProjectWithMemberPublic {
  id: string;
  name: string;
  description?: string;
  created_at?: string;
  updated_at?: string;
  members: ProjectMemberPublic[];
}

export interface ProjectMemberPublic {
  role: 'admin' | 'member';
  user: UserPublic;
}

export interface ProviderConfigPublic {
  id: string;
  name: string;
  base_url: string;
  api_key?: string;
  default_model: string;
  status: string;
  created_at?: string;
  updated_at?: string;
}

export interface ProviderConfig {
  name: string;
  base_url: string;
  api_key?: string;
  default_model: string;
  status?: string;
}

export interface DataSourcePublic {
  id: string;
  project_id: string;
  name: string;
  type: string;
  description?: string;
  config: Record<string, unknown>;
  swagger_json: Record<string, unknown>;
  extra_headers?: Record<string, string>;
  is_active: boolean;
  created_at?: string;
  updated_at?: string;
}

export interface DataSourceCreate {
  project_id: string;
  name: string;
  type?: string;
  description?: string;
  config?: Record<string, unknown>;
  swagger_json?: Record<string, unknown>;
  extra_headers?: Record<string, string>;
  is_active?: boolean;
}

export interface DataSourceUpdate {
  name?: string;
  type?: string;
  description?: string;
  config?: Record<string, unknown>;
  swagger_json?: Record<string, unknown>;
  extra_headers?: Record<string, string>;
  is_active?: boolean;
}

// Portfolio position type
export interface PortfolioPosition {
  ticker: string;
  quantity: number;
  average_cost: number;
  current_price?: number;
  market_value?: number;
  unrealized_pnl?: number;
}

// Realized gains type
export interface RealizedGains {
  total: number;
  by_ticker?: Record<string, number>;
  ytd?: number;
}

export interface PortfolioPublic {
  id: string;
  name: string;
  cash: number;
  margin_requirement: number;
  positions: PortfolioPosition[];
  realized_gains: RealizedGains;
  project_id?: string;
}

export interface PortfolioCreate {
  name: string;
  cash?: number;
  margin_requirement?: number;
  positions?: PortfolioPosition[];
  realized_gains?: RealizedGains;
  project_id?: string;
}

export interface AgentPublic {
  id: string;
  name: string;
  description: string;
  prompt: string;
  project_id?: string;
  created_at?: string;
  updated_at?: string;
}

export interface AgentCreate {
  name: string;
  description: string;
  prompt: string;
  project_id?: string;
}

export interface AgentUpdate {
  name?: string;
  description?: string;
  prompt?: string;
}

export interface WatchStockPublic {
  id: string;
  symbol: string;
  name?: string;
  price: number;
  change: number;
}

export interface AnalysisTaskPublic {
  id: string;
  task_type: string;
  cron?: string;
  tickers: string[];
  portfolio_id: string;
  provider_id: string;
  model_name: string;
  prompt?: string;
  status: 'active' | 'suspended';
  agent_ids: string[];
  project_id?: string;
  created_at?: string;
  updated_at?: string;
}

export interface AnalysisTaskCreate {
  task_type: string;
  cron?: string;
  tickers: string[];
  portfolio_id: string;
  provider_id: string;
  model_name: string;
  prompt?: string;
  status?: 'active' | 'suspended';
  agent_ids: string[];
  project_id?: string;
}

export interface AnalysisTaskUpdate {
  task_type?: string;
  cron?: string;
  tickers?: string[];
  portfolio_id?: string;
  provider_id?: string;
  model_name?: string;
  prompt?: string;
  status?: 'active' | 'suspended';
  agent_ids?: string[];
}

// Analysis execution context type
export interface AnalysisExecutionContext {
  start_time?: string;
  end_time?: string;
  error_message?: string;
  market_data?: Record<string, unknown>;
  user_inputs?: Record<string, unknown>;
}

// Analysis decision type
export interface AnalysisDecision {
  overall_recommendation?: string;
  confidence_score?: number;
  risk_level?: string;
  rationale?: string;
  additional_data?: Record<string, unknown>;
}

// Portfolio snapshot type for executions
export interface PortfolioSnapshot {
  id: string;
  name: string;
  cash: number;
  positions: PortfolioPosition[];
  margin_requirement: number;
  snapshot_time?: string;
}

export interface AnalysisTaskExecutionPublic {
  id: string;
  task_id?: string;
  tickers: string[];
  portfolio_id: string;
  portfolio?: PortfolioSnapshot;
  provider_id: string;
  model_name: string;
  prompt?: string;
  status: 'pending' | 'running' | 'completed' | 'failed' | 'cancelled';
  context?: AnalysisExecutionContext;
  decision?: AnalysisDecision;
  signals: TickerSignal[];
  agent_ids: string[];
  project_id?: string;
  created_at?: string;
  updated_at?: string;
}

export interface AnalysisTaskExecutionCreate {
  task_id?: string;
  tickers?: string[];
  portfolio_id?: string;
  provider_id?: string;
  model_name?: string;
  prompt?: string;
  agent_ids?: string[];
  data_source_ids?: string[];
}

export interface AnalysisTaskExecutionUpdate {
  status?: 'pending' | 'running' | 'completed' | 'failed' | 'cancelled';
  context?: AnalysisExecutionContext;
  decision?: AnalysisDecision;
  portfolio?: PortfolioSnapshot;
  signals?: TickerSignal[];
}

export interface TickerSignal {
  ticker: string;
  signal: 'buy' | 'sell' | 'hold' | 'strong_buy' | 'strong_sell';
  confidence: number; // 0-1 confidence score
  target_price?: number;
  current_price?: number;
  quantity?: number;
  reasoning?: string;
}

export interface TickerSignalPublic extends TickerSignal {
  id: string;
  created_at?: string;
  updated_at?: string;
}

export interface AgentDetail extends AgentPublic {
  config?: {
    [key: string]: unknown;
  };
  type?: string;
  createdAt?: string;
  updatedAt?: string;
}