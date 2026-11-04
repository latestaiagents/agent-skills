---
description: Analyze and optimize LLM API costs using current published pricing
---

# /cost-analyze

Analyze and optimize your LLM API costs using each provider's current published pricing.

## What I Need

To analyze your costs, provide:

1. **Which models are you using?** (exact model IDs from your code or billing console)
2. **Approximate monthly usage** (requests or tokens)
3. **Your current monthly bill** (optional, for validation)

Or share your code that calls the LLM API and I'll estimate costs.

## Pricing Sources

Prices change often, so I look them up instead of quoting from memory:

| Provider | Official pricing page |
|----------|-----------------------|
| Anthropic (Claude API) | https://platform.claude.com/docs/en/about-claude/pricing |
| OpenAI | https://openai.com/api/pricing/ |
| Google (Gemini API) | https://ai.google.dev/gemini-api/docs/pricing |

**Anthropic prompt caching** (see the pricing page for exact multipliers): cache writes cost more than base input (5-minute and 1-hour TTLs are priced separately), and cache reads cost a small fraction of base input. **Message Batches** are billed at a discount for asynchronous processing.

## Cost Analysis Workflow

### Step 1: Calculate Current Costs

```typescript
// Example calculation
// Hypothetical arithmetic: assumes $3 / $15 per 1M input/output tokens.
// Substitute the current prices for the model you actually use.
const usage = {
  model: MODEL_ID,
  requestsPerDay: 1000,
  avgInputTokens: 2000,
  avgOutputTokens: 500
};

const monthlyCost = calculateMonthlyCost(usage);
// Input: 1000 * 2000 * 30 = 60M tokens/month
// Output: 1000 * 500 * 30 = 15M tokens/month
// Cost: (60 * $3) + (15 * $15) = $180 + $225 = $405/month
```

### Step 2: Identify Optimization Opportunities

| Opportunity | Where the savings come from |
|-------------|-----------------------------|
| **Prompt Caching** | Repeated prefixes (system prompt, tools, documents) billed at the cache-read rate |
| **Model Routing** | Smaller models for simple tasks, validated with evals |
| **Prompt Optimization** | Fewer input/output tokens per call |
| **Batching** | Batch API discount for work that can wait (results within 24 hours) |

Actual savings depend on your traffic; estimate them from your own token logs.

### Step 3: Implement Optimizations

#### A. Prompt Caching (Anthropic)

```typescript
// Before: the full system prompt is billed at the base input rate on every call
const response = await anthropic.messages.create({
  model: MODEL_ID,
  max_tokens: 1024,
  system: longSystemPrompt,  // 4000 tokens, repeated every call
  messages: [{ role: 'user', content: userMessage }]
});

// After: cache hits on the system prompt are billed at the cache-read rate.
// The prefix must meet the model's minimum cacheable length to be cached.
const response = await anthropic.messages.create({
  model: MODEL_ID,
  max_tokens: 1024,
  system: [
    {
      type: 'text',
      text: longSystemPrompt,
      cache_control: { type: 'ephemeral' }  // Cache this
    }
  ],
  messages: [{ role: 'user', content: userMessage }]
});
```

#### B. Model Routing

```typescript
function selectModel(task: string, complexity: number): string {
  // Map tiers to current model IDs in config; check prices on the pricing page
  if (complexity < 3) return SMALL_MODEL_ID;
  if (complexity < 7) return MEDIUM_MODEL_ID;
  return LARGE_MODEL_ID;
}
```

#### C. Prompt Optimization

```markdown
Before (2000 tokens):
"You are a helpful AI assistant that helps users with their coding questions.
Please analyze the following code and provide detailed feedback about potential
issues, improvements, and best practices. Be thorough and comprehensive..."

After (500 tokens):
"Review this code. List: 1) bugs 2) improvements 3) security issues"
```

### Step 4: Projected Savings

I'll provide a comparison like this (illustrative numbers only; your report uses your usage and current prices):

```
## Cost Optimization Report (illustrative)

### Current State
- Monthly requests: 30,000
- Model: one mid-tier model for all requests
- Monthly cost: $405

### Optimized State
- Prompt caching: -$180 (repeated system prompts)
- Model routing: -$90 (60% routed to a smaller model)
- Prompt optimization: -$40 (25% shorter prompts)

### Projected Monthly Cost: $95
### Monthly Savings: $310 (77%)
```

## Quick Wins

| Action | Effort | Applies when |
|--------|--------|--------------|
| Enable prompt caching | Low | Large prefixes repeat across calls |
| Use a smaller model for simple tasks | Low | Evals show quality holds |
| Shorten system prompts | Medium | Prompts carry unused instructions |
| Use Batch API for async work | Medium | Results can wait |
| Implement semantic caching | High | Many near-duplicate queries |

---

**Share your usage details or API code and I'll analyze your costs.**
