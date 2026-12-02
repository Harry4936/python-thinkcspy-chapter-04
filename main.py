from chat import chat

temperatures = [1.0, 2.0, 3.0, 4.0, 5.0]

for temperature in temperatures:
    print(f"### Temperature {temperature}")

    for i in range(1, 6):
        response = chat("who are you", temperature)
        print(f"Response {i}: {response}")

    print()

