import random
import math
import matplotlib.pyplot as plt
import numpy as np

number_of_agents = 1000
total_years = 100

agents = []
GDP = 0
GDP_history = []
richest_agent = ""
richest_agent_money = 0
poorest_agent = ""
poorest_agent_money = 1000000000000000000
tax_rate = 0.35
forenames = ["John", "Mark", "Gabriel", "Joseph", "Aman", "Jake", "Veer", "Leo", "Alfred", "Channing", "Isla", "Lola", "Ines", "Ava", "Mela", "Isabella", "Erika", "Amelia", "Olivia", "Charlotte"]
surnames = ["Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis", "Martinez", "Evans", "Campbell"]
spending_types = ["Saver", "Spender", "Mixed"]

class Agent:
    def __init__(self, forename, surname, money, spending_type, salary):
        self.name = forename + " " + surname
        self.money = money
        self.spending_type = spending_type
        self.salary = salary

    def earn_money(self):
        self.money += math.floor(self.salary * (1 - tax_rate))
        salary_increase = random.randint(1, 5)
        if salary_increase == 5:
            self.salary *= random.choice([1.1, 1.2, 1.3, 1.4, 1.5])

    def spend_money(self):
        if self.spending_type == "Spender":
            spent = random.randint(10000, 90000)
        elif self.spending_type == "Mixed":
            spent = random.randint(4000, 60000)
        elif self.spending_type == "Saver":
            spent = random.randint(2000, 15000)
        elif self.spending_type == "Super Spender":
            spent = random.randint(50000, 250000)
        else:
            spent = 0
        if self.money > spent:
            self.money -= spent
        else:
            self.money = 0

for i in range(0, number_of_agents):
    spending_type_real = random.choice(spending_types)
    shopping_addict = random.randint(1, 1000)
    if shopping_addict == 666:
        spending_type_real = "Super Spender"
    agent = Agent(random.choice(forenames), random.choice(surnames), random.randint(1, 10000), spending_type_real, random.randint(15000, 100000))
    agents.append(agent)

for i in range(1, total_years+1):
    GDP = 0
    for agent in agents:
        agent.earn_money()
        agent.spend_money()
        GDP += agent.money
    GDP_history.append(GDP)
    GDP = "{:,}".format(GDP)
    print(f"Year {i} GDP: ${GDP}")
    up_or_down = random.randint(0, 1)
    if up_or_down == 0 and tax_rate > 0:
        tax_rate -= 0.01
    elif up_or_down == 1 and tax_rate < 100:
        tax_rate += 0.01

GDP = 0
for agent in agents:
    GDP += agent.money
    if agent.money > richest_agent_money:
        richest_agent = agent.name
        richest_agent_money = agent.money
    if agent.money < poorest_agent_money:
        poorest_agent = agent.name
        poorest_agent_money = agent.money

GDP_per_capita = GDP / len(agents)

GDP = "{:,}".format(GDP)
GDP_per_capita = "{:,}".format(GDP_per_capita)
richest_agent_money = "{:,}".format(richest_agent_money)
poorest_agent_money = "{:,}".format(poorest_agent_money)
tax_rate = math.floor(tax_rate * 100)

wealths = [agent.money for agent in agents]
wealths.sort()

#gini coefficient calculations
n = len(wealths)
cumulative = 0

for i, x in enumerate(wealths):
    cumulative += (2 * (i + 1) - n - 1) * x

gini = cumulative / (n * sum(wealths))
gini *= 100
gini = math.floor(gini)

print(f"\n- TOTAL STATS -\nGDP: ${GDP}\nGDP Per Capita: ${GDP_per_capita}\nRichest Agent: {richest_agent} with ${richest_agent_money}\nPoorest Agent: {poorest_agent} with ${poorest_agent_money}\nTax Rate: {tax_rate}%\nGini Coefficient: {gini}%")

xpoints = np.arange(1, total_years + 1)
ypoints = GDP_history

plt.plot(xpoints, ypoints, label="GDP per Capita over Time")
plt.show()
