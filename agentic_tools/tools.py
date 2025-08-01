from ast import mod
import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

from agents import Agent, GuardrailFunctionOutput, Runner, input_guardrail, function_tool
from models import PageIDCheckInput, EmailModel
from utils import INPUT_GAURDRAIL_INSTRUCTIONS, HTML_EMAIL_FORMATTER_INSTRUCTIONS, EMAIL_SENDER_INSTRUCTIONS

MODEL = os.getenv("MODEL")
SENDER_EMAIL = os.getenv("SENDER_EMAIL")
RECEIVER_EMAIL = os.getenv("RECEIVER_EMAIL")
SENDER_PASSWORD = os.getenv("SENDER_PASSWORD")

input_gaurdrail_agent = Agent(
    name="input_gaurdrail_agent",
    instructions=INPUT_GAURDRAIL_INSTRUCTIONS,
    model=MODEL,
    output_type=PageIDCheckInput,
)

@input_guardrail
async def page_id_gaurdrail_input(ctx, agent, message):
    result = await Runner.run(input_gaurdrail_agent, message, context=ctx.context)
    is_page_id_in_input = result.final_output.is_page_id_in_input
    return GuardrailFunctionOutput(
        output_info={"found_page_id": result.final_output.page_id},
        tripwire_triggered=(not is_page_id_in_input)
    )


@function_tool
def send_html_email(subject: str, html_body: str):
    subject = "Today's Daily Revision"
    message = MIMEMultipart()
    message['From'] = SENDER_EMAIL
    message['To'] = RECEIVER_EMAIL
    message['Subject'] = subject
    message.attach(MIMEText(html_body, 'html'))

    try:
        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls()
            server.login(SENDER_EMAIL, SENDER_PASSWORD)
            server.sendmail(SENDER_EMAIL, RECEIVER_EMAIL, message.as_string())
            print("Email sent successfully")
    except Exception as e:
        print(f"Error occurred:{e}")

html_email_formatter_agent = Agent(
    name="HTML email formatting agent",
    instructions=HTML_EMAIL_FORMATTER_INSTRUCTIONS,
    model=MODEL,
    output_type=EmailModel,
)
html_email_formatter_tool = html_email_formatter_agent.as_tool(
    tool_name="html_email_formatter",
    tool_description="A tool to format the email body in HTML format",
)

email_sender = Agent(
    name="email_sender",
    instructions=EMAIL_SENDER_INSTRUCTIONS,
    model=MODEL,
    tools=[html_email_formatter_tool, send_html_email],
    handoff_description="Convert the input text into a HTML email body and send it",
)