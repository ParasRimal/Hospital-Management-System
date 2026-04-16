class Doctor:
    """A class that deals with the Doctor operations"""

    def __init__(self,doctor_id, first_name, surname, speciality):
        
        self.__first_name = first_name
        self.__surname = surname
        self.__speciality = speciality
        self.__patients = []
        self.__doctor_id = doctor_id

    def full_name(self):
        return f"{self.__first_name} {self.__surname}"

    def get_first_name(self):
        return self.__first_name

    def set_first_name(self, new_first_name):
        self.__first_name = new_first_name

    def get_surname(self):
        return self.__surname

    def set_surname(self, new_surname):
        self.__surname = new_surname
    

    def get_doctor_id(self):
        return self.__doctor_id
    

    def get_speciality(self):
        return self.__speciality

    def set_speciality(self, new_speciality):
        self.__speciality = new_speciality    

    def add_patient(self, patient):
        self.__patients.append(patient)

    def __str__(self):
        return f'{self.full_name():^30}|{self.__speciality:^15}'
    
    def to_dict(self):
        return {
            "first_name": self.__first_name,
            "surname": self.__surname
    }
    @classmethod
    def from_dict(cls, data):
        return cls(
            first_name = data.get('first_name', None),
            surname = data.get('surname', None),
            

        )
