// Provider service to encapsulate common AI providers and their configurations

export interface ProviderTemplate {
  id: string;
  name: string;
  displayName: string;
  baseUrl: string;
  defaultModels: string[];
  requiresApiKey: boolean;
  documentationUrl?: string;
}

// Predefined provider templates
export const PROVIDER_TEMPLATES: ProviderTemplate[] = [
  {
    id: 'openai',
    name: 'openai',
    displayName: 'OpenAI',
    baseUrl: 'https://api.openai.com/v1',
    defaultModels: ['gpt-4', 'gpt-4-turbo', 'gpt-3.5-turbo'],
    requiresApiKey: true,
    documentationUrl: 'https://platform.openai.com/docs'
  },
  {
    id: 'anthropic',
    name: 'anthropic',
    displayName: 'Anthropic',
    baseUrl: 'https://api.anthropic.com/v1',
    defaultModels: ['claude-3-5-sonnet-20240620', 'claude-3-opus-20240229', 'claude-3-sonnet-20240229'],
    requiresApiKey: true,
    documentationUrl: 'https://docs.anthropic.com/en/docs'
  },
  {
    id: 'google',
    name: 'google',
    displayName: 'Google Gemini',
    baseUrl: 'https://generativelanguage.googleapis.com/v1beta',
    defaultModels: ['gemini-1.5-pro', 'gemini-1.5-flash', 'gemini-1.0-pro'],
    requiresApiKey: true,
    documentationUrl: 'https://ai.google.dev/gemini-api/docs'
  },
  {
    id: 'azure',
    name: 'azure',
    displayName: 'Azure OpenAI',
    baseUrl: 'https://YOUR_RESOURCE_NAME.openai.azure.com/openai/deployments/YOUR_DEPLOYMENT_NAME',
    defaultModels: ['gpt-4', 'gpt-35-turbo'],
    requiresApiKey: true,
    documentationUrl: 'https://learn.microsoft.com/en-us/azure/ai-services/openai/'
  },
  {
    id: 'local',
    name: 'local',
    displayName: 'Local Model',
    baseUrl: 'http://localhost:11434/v1',
    defaultModels: ['llama3', 'mistral', 'codellama'],
    requiresApiKey: false,
    documentationUrl: 'https://ollama.ai'
  },
  {
    id: 'custom',
    name: 'custom',
    displayName: 'Custom Provider',
    baseUrl: '',
    defaultModels: [],
    requiresApiKey: true
  }
];

// Get provider template by name
export function getProviderTemplate(providerName: string): ProviderTemplate | undefined {
  return PROVIDER_TEMPLATES.find(template => template.name === providerName);
}

// Get default models for a provider
export function getDefaultModels(providerName: string): string[] {
  const template = getProviderTemplate(providerName);
  return template ? template.defaultModels : [];
}

// Get base URL for a provider
export function getBaseUrl(providerName: string): string {
  const template = getProviderTemplate(providerName);
  return template ? template.baseUrl : '';
}

// Check if provider requires API key
export function requiresApiKey(providerName: string): boolean {
  const template = getProviderTemplate(providerName);
  return template ? template.requiresApiKey : true;
}

// Get display name for a provider
export function getProviderDisplayName(providerName: string): string {
  const template = getProviderTemplate(providerName);
  return template ? template.displayName : providerName;
}