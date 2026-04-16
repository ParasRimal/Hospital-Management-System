
class Patient:
    """Patient class"""
   

    def __init__(self, id, first_name, surname, age, contact, postcode, address, symptoms, family_id, appointment_date):
        self.__first_name = first_name
        self.__surname = surname
        self.__age = age
        self.__contact = contact
        self.__postcode = postcode
        self.__address = address
        self.__symptoms = symptoms
        self.__family_id = family_id
        self.__doctor = None
        self.id = id
        self.__appointment_date = appointment_date
       

    def to_dict(self):
        """Converts a Patient object to a dictionary for JSON serialization."""
        return {
            "first_name": self.__first_name,
            "surname": self.__surname,
            "age": self.__age,
            "contact": self.__contact,
            "postcode": self.__postcode,
            "address": self.__address,
            "symptoms": self.__symptoms,
            "family_id": self.__family_id,
            "doctor_id": self.__doctor.get_doctor_id() if self.__doctor else None,
            "appointment_date": self.__appointment_date
            
        } 
         
    @classmethod
    def from_dict(cls, data):
        return cls(
            id = data.get("id", 0),  # Default to 0 if missing
            first_name = data.get("first_name", "Unknown"),
            surname = data.get("surname", "Unknown"),
            age = data.get("age", 0),
            contact = data.get("contact", "N/A"),
            postcode = data.get("postcode", "N/A"),
            address= data.get("address", "N/A"),
            symptoms = data.get("symptoms", "N/A"),
            family_id = data.get("family_id", "N/A"),  # Ensure family_id is loaded
            appointment_date = data.get("appointment_date", "N/A")
        )
    
    def full_name(self):
        return f"{self.__first_name} {self.__surname}"

    def assign_doctor(self, doctor):
        self.__doctor = doctor

    def get_doctor(self):
        """Returns the assigned doctor"""
        return self.__doctor    

    def get_age(self):
        return self.__age   

    def get_contact(self):
        return self.__contact 
    
    def get_postcode(self):
        return self.__postcode
    
    def get_address(self):
        return self.__address
    
    def get_symptoms(self):
        return self.__symptoms
    
    def get_family_id(self):
        return self.__family_id
        
    def get_appointment_date(self):
        return self.__appointment_date
    
    def __str__(self):
        doctor_name = self.__doctor.full_name() if self.__doctor else "None"
        return f'{self.id:<5} |{self.full_name():^30}|{doctor_name:^30}|{self.__age:^5}|{self.__contact:^15}|{self.__postcode:^10}|{self.__address:^20}|{self.__symptoms:^20}|{self.__family_id:^10}|{self.__appointment_date:10}'
    
    