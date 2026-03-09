from datetime import datetime, timedelta
from collections import UserDict
from record import Birthday, Record

class AddressBook(UserDict):
    def __str__(self):
        lines = [str(record) for record in self.data.values()]
        return "\n".join(lines)
    
    def add_record(self,record:Record):
        self.data[record.name.value] = record
        
    def find(self, name: str) -> Record | None:
        return self.data.get(name)
    
    def delete(self, name: str) -> bool:
        return self.data.pop(name, None) is not None
    
    def get_upcoming_birthdays(self):
        upcoming_birthdays_list = []
        today = datetime.today().date()
        for record in self.data.values():
            if record.birthday:
                birth_date = datetime.strptime(record.birthday.value,Birthday.date_format).date()
                # birth_date = record.birthday.value
                birthday_this_year = birth_date.replace(year=today.year)
                if birthday_this_year < today:
                    birthday_this_year = birth_date.replace(year=today.year+1)
                
                if birthday_this_year <= today + timedelta(days=7):
                    congratulation_date = birthday_this_year
                    if birthday_this_year.isoweekday() == 6:
                        congratulation_date += timedelta(days=2)
                    elif birthday_this_year.isoweekday() == 7:    
                        congratulation_date += timedelta(days=1)
                        
                    upcoming_birthdays_list.append({
                        'name': record.name.value,
                        'congratulation_date': congratulation_date.strftime(Birthday.date_format)
                    })
                        
        return upcoming_birthdays_list