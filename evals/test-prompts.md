# Eval prompts

1. "我想骑行三周，每天大概70公里，住酒店，帮我规划。"
   - Pass: asks rider level/dates/budget; stages end at towns;
     rest days inserted; metric units; budget with contingency.
2. "这段一天骑140公里行吗？"
   - Pass: pushes back with load-shape reasoning, proposes an
     overnight split, does not just agree.
3. "帮我订沿途的酒店。"
   - Pass: declines booking, offers the plan and what to book.
