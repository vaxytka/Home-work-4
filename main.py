import random

class Pet:
    def __init__(self, name):
        self.name = name
        self.hunger = 5

    def eat(self):
        if self.hunger > 0:
            self.hunger -= 1
            print(f"{self.name} поїла. Рівень голоду: {self.hunger}")

class Job:
    def __init__(self, title, salary):
        self.title = title
        self.salary = salary

class Human:
    def __init__(self, name, job):
        self.name = name
        self.job = job
        self.money = 0

    def work(self):
        bonus = random.randint(10, 50)
        total_earned = self.job.salary + bonus
        self.money += total_earned
        print(f"{self.name} відпрацював день як {self.job.title}.")
        print(f"Зароблено: {total_earned}. Баланс: {self.money}")

    def feed_pet(self, pet):
        cost = 20
        if self.money >= cost:
            self.money -= cost
            print(f"{self.name} купив їжу для кішки {pet.name} за {cost}.")
            pet.eat()
        else:
            print(f"У {self.name} недостатньо грошей ({self.money}), щоб нагодувати {pet.name}.")

my_job = Job("Програміст", 100)
man = Human("Олег", my_job)
cat = Pet("Маруся")

man.work()
man.feed_pet(cat)
