class DigitalSchool:

    # Constructor
    def __init__(self, name, city, country, courses):
        self.__name = name
        self.__city = city
        self.__country = country
        self.__courses = courses

    # Getters and setters

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, value):
        self.__name = value

    @property
    def city(self):
        return self.__city

    @city.setter
    def city(self, value):
        self.__city = value

    @property
    def country(self):
        return self.__country

    @country.setter
    def country(self, value):
        self.__country = value

    @property
    def courses(self):
        return self.__courses

    @courses.setter
    def courses(self, value):
        self.__courses = value

    # Show school information
    def show_school_info(self):
        return {
            "Name": self.__name,
            "City": self.__city,
            "Country": self.__country,
            "Courses": self.__courses
        }

    # Method reserved for subclasses
    def organize_hackathon(self):
        raise NotImplementedError(
            "Subclass must implement this method."
        )


# Subclass DS_Sarajevo
class DS_Sarajevo(DigitalSchool):

    def __init__(self, name, city, country, courses, student_number):

        # Call parent constructor
        super().__init__(name, city, country, courses)

        # Private attribute
        self.__student_number = student_number

    # Spring Code Fest method
    def SCF(self):
        print(
            "Spring Code Fest (SCF) is organized "
            "at Digital School Sarajevo!"
        )

    # Override parent method
    def organize_hackathon(self):
        print(
            "Digital School Sarajevo organizes a hackathon "
            "where students work in teams, create projects "
            "and compete in programming challenges."
        )


# ==================================
# EXAMPLE OF USAGE
# ==================================

# Create an instance of DS_Sarajevo
school = DS_Sarajevo(
    "Code Academy Sarajevo",
    "Sarajevo",
    "Bosnia and Herzegovina",
    ["Python", "Java", "HTML & CSS", "Web Development"],
    180
)

# Display school information
print("SCHOOL INFORMATION:")
print(school.show_school_info())

# Call SCF method
print("\nSPRING CODE FEST:")
school.SCF()

# Call organize_hackathon method
print("\nHACKATHON:")
school.organize_hackathon()

# Change city using setter
school.city = "Mostar"

# Display updated information
print("\nUPDATED SCHOOL INFORMATION:")
print(school.show_school_info())