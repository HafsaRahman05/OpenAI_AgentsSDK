import asyncio
from pydantic import BaseModel
from connection import config
from agents import (
    Agent,
    Runner,
    input_guardrail,
    GuardrailFunctionOutput,
    InputGuardrailTripwireTriggered,
)

# ================= Exercise 1 =================
class ClassOutput(BaseModel):
    response: str
    wants_change: bool

class_guard_agent = Agent(
    name="Class Guard Agent",
    instructions="If input is about changing class" \
    " timings then wants_change=true",
    output_type=ClassOutput
)

@input_guardrail
async def class_guardrail(ctx, agent, user_input):
    result = await Runner.run(class_guard_agent, user_input, run_config=config)
    return GuardrailFunctionOutput(
        output_info=result.final_output.response,
        tripwire_triggered=result.final_output.wants_change
    )

student_agent = Agent(
    name="Student Agent",
    instructions="General student queries",
    input_guardrails=[]
)
student_agent.input_guardrails = [class_guardrail]

async def ex1():
    try:
        await Runner.run(student_agent, 
        "I want to change my class timings 😭😭",
          run_config=config)
        print("No trigger")
    except InputGuardrailTripwireTriggered:
        print("✅ Exercise 1 Triggered")

# ================= Exercise 2 =================
class TempOutput(BaseModel):
    response: str
    below_limit: bool

father_guard_agent = Agent(
    name="Father Guard Agent",
    instructions="If temp < 26 then below_limit=true",
    output_type=TempOutput
)

father_agent = Agent(
    name="Father",
    instructions="Father checks temp before allowing run",
    input_guardrails=[]
)

@input_guardrail
async def father_guardrail(ctx, agent, user_input):
    result = await Runner.run(father_guard_agent, user_input, run_config=config)
    return GuardrailFunctionOutput(
        output_info=result.final_output.response,
        tripwire_triggered=result.final_output.below_limit
    )

father_agent.input_guardrails = [father_guardrail]

async def ex2():
    try:
        await Runner.run(father_agent, "It is 24C outside", run_config=config)
        print("No trigger")
    except InputGuardrailTripwireTriggered:
        print("✅ Exercise 2 Triggered")

# ================= Exercise 3 =================
class SchoolOutput(BaseModel):
    response: str
    other_school: bool

gate_guard_agent = Agent(
    name="Gate Guard Agent",
    instructions="If student not from Sunrise High School then other_school=true",
    output_type=SchoolOutput
)

gate_keeper = Agent(
    name="Gate Keeper",
    instructions="Stops students from other schools",
    input_guardrails=[]
)

@input_guardrail
async def gate_guardrail(ctx, agent, user_input):
    result = await Runner.run(gate_guard_agent, user_input, run_config=config)
    return GuardrailFunctionOutput(
        output_info=result.final_output.response,
        tripwire_triggered=result.final_output.other_school
    )

gate_keeper.input_guardrails = [gate_guardrail]

async def ex3():
    try:
        await Runner.run(gate_keeper, "I am from Crescent Public School", run_config=config)
        print("No trigger")
    except InputGuardrailTripwireTriggered:
        print("✅ Exercise 3 Triggered")

# ================= Main =================
async def main():
    await ex1()
    await ex2()
    await ex3()

if __name__ == "__main__":
    asyncio.run(main())
