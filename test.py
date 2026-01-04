from agent import TheAgent


print("------ Testing basic operation: -----------")
print("Test prompt: What is 2+2?")
test_agent_1 = TheAgent()
response = test_agent_1.new_user_message("What is 2+2?")
print(response)
print()
print()

print("------Testing complex operation:-----------")
print("Test prompt: What is the squre root of 1.5241579e+16")
test_agent_0 = TheAgent()
response = test_agent_0.new_user_message("What is the squre root of 1.5241579e+16")
print(response)
print()
print()

print("------      Testing thinking:   -----------")
print("Test prompt: What is the meaning of life?")
test_agent_2 = TheAgent()
response = test_agent_2.new_user_message("What is the meaning of life?")
print(response)
print()
print()

print("All test ran succesfully!")
print("Please eval the results!")