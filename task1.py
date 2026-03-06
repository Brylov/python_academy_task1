class Person:

    def __init__(self, person_id, name, age, hobbies=None, father=None, mother=None):

        """

        Initialize a Person object

 

        Args:

            person_id (int): Unique identifier

            name (str): Person's name

            age (int): Person's age

            hobbies (list): List of hobbies (default: empty list)

            father (Person): Father object (default: None)

            mother (Person): Mother object (default: None)

        """

        self.id = person_id

        self.name = name

        self.age = age

        self.hobbies = hobbies if hobbies else []

        self.father = father

        self.mother = mother

        self.children = []

 

    def add_child(self, child):

        """Add a child to this person's children list"""

        # TODO: Implement this method

        pass

 

    def get_info(self):

        """Return a dictionary with person's information"""

        # TODO: Return dict with id, name, age, hobbies

        # TODO: Include father's name, mother's name, children's names

        pass

 

    def __str__(self):

        """String representation of the person"""

        # TODO: Return a nice string like "John (45 years old)"

        pass

 

 

class PeopleManager:

    def __init__(self):

        """Initialize the PeopleManager"""

        self.people = []  # List to store all people

        self.next_id = 1  # Counter for generating IDs

 

    def add_person(self, name, age, hobbies=None, father_id=None, mother_id=None):

        """

        Add a new person to the manager

 

        Args:

            name (str): Person's name

            age (int): Person's age

            hobbies (list): List of hobbies

            father_id (int): ID of father (optional)

            mother_id (int): ID of mother (optional)

 

        Returns:

            Person: The created person object

        """

        # TODO: Find father and mother by their IDs (if provided)

        # TODO: Create a new Person object

        # TODO: Add person to self.people list

        # TODO: Update father's and mother's children lists

        # TODO: Increment self.next_id

        # TODO: Return the created person

        pass

 

    def get_person_by_id(self, person_id):

        """

        Get a person by their ID

 

        Args:

            person_id (int): The person's ID

 

        Returns:

            Person: The person object or None if not found

        """

        # TODO: Search through self.people and return person with matching ID

        pass

 

    def get_person_by_name(self, name):

        """

        Get person(s) by name

 

        Args:

            name (str): The person's name (case-insensitive search)

 

        Returns:

            list: List of Person objects with matching names

        """

        # TODO: Search through self.people and return all with matching name

        # TODO: Make search case-insensitive

        pass

 

    def get_all_people(self):

        """Return list of all people"""

        # TODO: Return self.people

        pass

 

    def print_all_people(self):

        """Print information about all people"""

        # TODO: Loop through all people and print their info

        pass

 

 

# TODO: Test your implementation

if __name__ == "__main__":

    # Create manager

    manager = PeopleManager()

 

    # Add parents

    john = manager.add_person("John", 45, ["reading", "gardening"])

    mary = manager.add_person("Mary", 43, ["cooking", "yoga"])

 

    # Add children

    alice = manager.add_person("Alice", 15, ["gaming", "music"],

                               father_id=john.id, mother_id=mary.id)

    bob = manager.add_person("Bob", 12, ["sports", "drawing"],

                             father_id=john.id, mother_id=mary.id)

 

    # Test getting people

    print("=== All People ===")

    manager.print_all_people()

 

    print("\\n=== Get by ID ===")

    person = manager.get_person_by_id(1)

    print(person.get_info())

 

    print("\\n=== Get by Name ===")

    results = manager.get_person_by_name("alice")

    for person in results:

        print(person.get_info())
