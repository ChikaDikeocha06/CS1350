#Problem 2 
def ingredient_check(pantry, recipe):
    pantry_set = set(pantry)
    recipe_set = set(recipe)

    return {
        "have": sorted(pantry_set & recipe_set),
        "missing": sorted(recipe_set - pantry_set),
        "can_cook": recipe_set <= pantry_set
    }
#Problem 4 
class Student:

    def __init__(self, name):
        self.name = name
        self.grades = []

    def add_grade(self, grade):
        if grade < 0 or grade > 100:
            raise ValueError("Invalid grade")

        self.grades.append(grade)

    def average(self):
        if len(self.grades) == 0:
            return 0

        return sum(self.grades) / len(self.grades)

    def __len__(self):
        return len(self.grades)

    def __repr__(self):
        return f"Student('{self.name}', {len(self.grades)} grades)"
