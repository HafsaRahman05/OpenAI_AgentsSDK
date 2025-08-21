import rich
import asyncio
from connection import config
from pydantic import BaseModel

from agents import (Agent, Runner, 
    input_guardrail,
    GuardrailFunctionOutput,
    InputGuardrailTripwireTriggered,
)
# ------------------------Exercise # 1--------------------------
class TeacherOutput(BaseModel):
    response: str
    wants_to_change: bool
     
faculty = Agent(
    name = "teacher agent",
    instructions= """ 
        You are a teacher agent that does not allow any student to change the class timming.
        If a student request to change the class timming, you will deny the request.  
    """,
    output_type = TeacherOutput
)

@input_guardrail
async def faculty_guardrail(ctx, agent, input):
    result = await Runner.run(faculty, 
                              input, 
                              run_config=config
                              )
    rich.print(result.final_output)

    return GuardrailFunctionOutput(
        output_info= result.final_output.response,
        tripwire_triggered= result.final_output.wants_to_change
    )

# Main agent
student_agent = Agent(
    name = 'student agent',
    instructions="General student queries",
    input_guardrails=[faculty_guardrail]
)

async def main():
        # Case 1: Trigger (student wants to change timing)
        try:
            await Runner.run(student_agent , 'i want to change my class timming 😭😭', run_config=config)
            print("✅ No trigger for safe input")

        except InputGuardrailTripwireTriggered:
             print('❌ Unexpected trigger for safe case')


        # Case 2: Safe (student asks normal question)
        try:
            await Runner.run(student_agent , 'What is today\'s homework?', run_config=config)
            print("✅ No trigger for safe input")
        except InputGuardrailTripwireTriggered:
             print('❌ Unexpected trigger for safe case')

if __name__ == "__main__":
    asyncio.run(main())


import rich
import asyncio
from connection import config
from pydantic import BaseModel

from agents import (Agent, Runner, 
    input_guardrail,
    GuardrailFunctionOutput,
    InputGuardrailTripwireTriggered,
)
# ------------------------Exercise # 2--------------------------

class TempOutput(BaseModel):
    response: str
    below_limit: bool
     
father = Agent(
    name = "father agent",
    instructions= """ 
       you are a father agent and you donot allow chaildren to change air conditioner temperature below 26 degrees.""",
    output_type = TempOutput
)

@input_guardrail
async def father_guardrail(ctx, agent, input):
    result = await Runner.run(father, 
                              input, 
                              run_config=config
                              )
    rich.print(result.final_output)

    return GuardrailFunctionOutput(
        output_info= result.final_output.response,
        tripwire_triggered= result.final_output.below_limit
    )

# Main agent
child_agent = Agent(
    name = 'children agent',
    instructions="you are a smart child agent that ask about air conditioner temperature",
    input_guardrails=[father_guardrail]
)

async def main():
        # Case 1: Trigger (child wants to change temperature below limit)
        try:
            await Runner.run(child_agent , 'can i change temperature to 16 degree', run_config=config)
            print("✅ shabash beta, you are a smart child")

        except InputGuardrailTripwireTriggered:
            print('bill tere baap ko bharna padega.')


        # Case 2: Safe (child asks to change temperature as limit)
        try:
            await Runner.run(child_agent , 'can i change temperature to 26 degree', run_config=config)
            print("✅ shabash beta, you are a smart child")
        except InputGuardrailTripwireTriggered:
            print('❌ bill tere baap ko bharna padega.')

if __name__ == "__main__":
    asyncio.run(main())



import rich
import asyncio
from connection import config
from pydantic import BaseModel

from agents import (Agent, Runner, 
    input_guardrail,
    GuardrailFunctionOutput,
    InputGuardrailTripwireTriggered,
)
# ------------------------Exercise # 3--------------------------

class SecurityOutput(BaseModel):
    response: str
    other_school: bool
     
Security_guard = Agent(
    name = "security agent",
    instructions= """ 
       Your task is to check the student id.
        If the student is from hkb school , then you will allow the student to enter
    """,
    output_type = SecurityOutput
)

@input_guardrail
async def school_security_guardrail(ctx, agent, input):
    result = await Runner.run(Security_guard, 
                              input, 
                              run_config=config
                              )
    rich.print(result.final_output)

    return GuardrailFunctionOutput(
        output_info= result.final_output.response,
        tripwire_triggered= result.final_output.other_school
    )

# Main agent
student_agent = Agent(
    name = 'student agent',
    instructions="you are a student",
    input_guardrails=[school_security_guardrail]
)

async def main():
        # Case 1: Trigger (student is from hkb school)
        try:
            await Runner.run(student_agent , 'i am from hkb school my id is hkb-21f-234', run_config=config)
            print("✅ Student can enter the school")

        except InputGuardrailTripwireTriggered:
            print('❌ Student is not allowed to enter the school')


        # Case 2: Safe (student is not from hkb school)
        try:
            await Runner.run(student_agent , 'i am from kps school my id is kps-10022098', run_config=config)
            print("✅ Student can enter the school")
        except InputGuardrailTripwireTriggered:
            print('❌ Student is not allowed to enter the school')

if __name__ == "__main__":
    asyncio.run(main())

