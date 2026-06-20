# Teacher class
class Teacher:
    def __init__(self, first_name, last_name, age, email, can_teach_subjects):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.email = email
        self.can_teach_subjects = can_teach_subjects

        # Subjects assigned during schedule creation
        self.assigned_subjects = set()

def create_schedule(subjects, teachers):
    #Creates a schedule using a greedy set cover algorithm.
    # At each step: Select the teacher who can cover the largest number of uncovered subjects. If there is a tie, select the younger teacher.

    uncovered_subjects = set(subjects)
    selected_teachers = []

    while uncovered_subjects:
        best_teacher = None
        best_covered_subjects = set()

        # Find the best teacher for the current step
        for teacher in teachers:
            covered_subjects = (
                teacher.can_teach_subjects & uncovered_subjects
            )

            if (
                len(covered_subjects) > len(best_covered_subjects)
                or (
                    len(covered_subjects) == len(best_covered_subjects)
                    and len(covered_subjects) > 0
                    and best_teacher is not None
                    and teacher.age < best_teacher.age
                )
            ):
                best_teacher = teacher
                best_covered_subjects = covered_subjects

        # If no teacher can cover remaining subjects, it is impossible to create a complete schedule
        if not best_teacher or not best_covered_subjects:
            return None

        # Assign subjects to the selected teacher
        best_teacher.assigned_subjects = best_covered_subjects

        selected_teachers.append(best_teacher)

        # Remove covered subjects from the uncovered set
        uncovered_subjects -= best_covered_subjects

        # Remove selected teacher from future consideration
        teachers.remove(best_teacher)

    return selected_teachers

if __name__ == '__main__':
    # Set of all subjects
    subjects = {
        'Математика',
        'Фізика',
        'Хімія',
        'Інформатика',
        'Біологія'
    }

    # List of teachers
    teachers = [
        Teacher(
            'Олександр',
            'Іваненко',
            45,
            'o.ivanenko@example.com',
            {'Математика', 'Фізика'}
        ),
        Teacher(
            'Марія',
            'Петренко',
            38,
            'm.petrenko@example.com',
            {'Хімія'}
        ),
        Teacher(
            'Сергій',
            'Коваленко',
            50,
            's.kovalenko@example.com',
            {'Інформатика', 'Математика'}
        ),
        Teacher(
            'Наталія',
            'Шевченко',
            29,
            'n.shevchenko@example.com',
            {'Біологія', 'Хімія'}
        ),
        Teacher(
            'Дмитро',
            'Бондаренко',
            35,
            'd.bondarenko@example.com',
            {'Фізика', 'Інформатика'}
        ),
        Teacher(
            'Олена',
            'Гриценко',
            42,
            'o.grytsenko@example.com',
            {'Біологія'}
        ),
    ]

    # Create schedule
    schedule = create_schedule(subjects, teachers)

    # Print result
    if schedule:
        print("Розклад занять:")

        for teacher in schedule:
            print(
                f"{teacher.first_name} {teacher.last_name}, "
                f"{teacher.age} років, email: {teacher.email}"
            )
            print(
                f"   Викладає предмети: "
                f"{', '.join(teacher.assigned_subjects)}\n"
            )
    else:
        print("Неможливо покрити всі предмети наявними викладачами.")