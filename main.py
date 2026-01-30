import requests


url = "https://api.api-ninjas.com/v1/facts"

headers = {"X-Api-Key": "E1k8ECmnunPk4C3kz2UlgaaZRa7gSYpxVpjok312"}

def get_random_technology_facts():
    response = requests.get(url, headers=headers)
    print(response)
    if response.status_code == 200:
        facts_data = response.json()
        print(f"Did you know? {facts_data[0]['fact']}")
    else:
        print("Failed to fetch facts")


while True:
    user_input = input("Press Enter to get a random technology fact or type 'q' to quit: ")
    if user_input.lower() == 'q':
        break

    get_random_technology_facts()