import re
import random

class LawBot:
    def __init__(self):
        self.legal_database = {
            "contract_formation": [
                {
                    "case_name": "Carlill v Carbolic Smoke Ball Co",
                    "citation": "[1893] 1 QB 256",
                    "summary": "Established the principle of offer and acceptance in contract law, particularly regarding unilateral contracts."
                },
                {
                    "case_name": "Pharmaceutical Society of Great Britain v Boots Cash Chemists",
                    "citation": "[1953] 1 QB 401",
                    "summary": "Established that display of goods is an invitation to treat, not an offer."
                }
            ],
            "negligence": [
                {
                    "case_name": "Donoghue v Stevenson",
                    "citation": "[1932] AC 562",
                    "summary": "Established the modern tort of negligence and the 'neighbour principle'."
                },
                {
                    "case_name": "Caparo Industries plc v Dickman",
                    "citation": "[1990] 2 AC 605",
                    "summary": "Established the three-stage test for duty of care in negligence."
                }
            ],
            "criminal_law_theft": [
                {
                    "case_name": "R v Hinks",
                    "citation": "[2000] UKHL 53",
                    "summary": "Dealt with the issue of appropriation in theft, particularly regarding gifts."
                }
            ]
        }

    def find_case(self, query):
        query = query.lower()
        results = []
        for area, cases in self.legal_database.items():
            if query in area:
                results.extend(cases)
            else:
                for case in cases:
                    if query in case["case_name"].lower() or query in case["summary"].lower():
                        results.append(case)
        return results

    def generate_response(self, query):
        cases = self.find_case(query)
        if cases:
            response = "Here are some relevant cases:\n"
            for case in cases:
                response += f"- {case['case_name']} ({case['citation']}): {case['summary']}\n"
            return response
        else:
            return "I couldn't find any relevant cases for your query. Please try a different search term."

    def greet(self):
        greetings = ["Hello! How can I help you with legal citations today?",
                     "Hi there! Ready to explore case law?",
                     "Greetings! What legal questions do you have?"]
        return random.choice(greetings)

    def farewell(self):
        farewells = ["Goodbye! Let me know if you need anything else.",
                     "Farewell! Happy legal research!",
                     "Bye! I hope I was helpful."]
        return random.choice(farewells)

# Example Usage (No user input)
lawbot = LawBot()
print(lawbot.greet())
query1 = "contract formation"
response1 = lawbot.generate_response(query1)
print(response1)

query2 = "Donoghue v Stevenson"
response2 = lawbot.generate_response(query2)
print(response2)

query3 = "theft"
response3 = lawbot.generate_response(query3)
print(response3)

print(lawbot.farewell())