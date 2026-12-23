"""
Customer Agent - Simulates a customer seeking support
"""

import os
from uagents import Agent, Context, Protocol
from support_agent import SupportTicket, SupportResponse

customer_agent = Agent(
    name="customer_agent",
    seed="customer_agent_seed_phrase_ETHMem_2024",
    mailbox=os.getenv("AGENT_MAILBOX_KEY")
)

customer_protocol = Protocol(name="CustomerRequestProtocol", version="1.0.0")

@customer_protocol.on_interval(period=60.0)
async def send_support_request(ctx: Context):
    """Send support tickets periodically"""
    support_address = "agent1q..."  # Set in support_system.py
    
    ctx.logger.info("📤 Sending support ticket...")
    
    ticket = SupportTicket(
        customer_id="CUST-001",
        issue_description="I can't log into my account. Keep getting 'Invalid credentials' error even though my password is correct.",
        customer_history="",
        category="technical",
        priority="normal"
    )
    
    await ctx.send(support_address, ticket)
    ctx.logger.info("✅ Support ticket sent")

@customer_protocol.on_message(model=SupportResponse)
async def receive_support_response(ctx: Context, sender: str, msg: SupportResponse):
    """Handle support response"""
    ctx.logger.info("\n" + "="*60)
    ctx.logger.info("🎧 SUPPORT RESPONSE RECEIVED")
    ctx.logger.info("="*60)
    ctx.logger.info(f"🎫 Ticket: {msg.ticket_id}")
    ctx.logger.info(f"💡 Solution: {msg.solution}")
    ctx.logger.info("📝 Suggestions:")
    for i, sug in enumerate(msg.suggestions, 1):
        ctx.logger.info(f"   {i}. {sug}")
    ctx.logger.info(f"⏱️ Estimated Resolution: {msg.estimated_resolution_time}")
    ctx.logger.info("="*60 + "\n")

customer_agent.include(customer_protocol)

if __name__ == "__main__":
    print(f"👤 Customer Agent: {customer_agent.address}")
    customer_agent.run()
