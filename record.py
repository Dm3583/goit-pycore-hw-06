from field import Field

class Name(Field):
  def __init__(self, name):
    super().__init__(name)   

class Phone(Field):
  def __init__(self, phone):
    if not phone.isdigit():
      raise ValueError("Мають бути лише цифри")
    
    if len(phone) != 10:
      raise ValueError("В телефоні має бути 10 цифер")
    super().__init__(phone)

class Record:
  def __init__(self, name):
      self.name = Name(name)
      self.phones = []

  def __str__(self):
      return f"Contact name: {self.name.value}, phones: {'; '.join(p.value for p in self.phones)}"
  
  def add_phone(self, phone):
    if any(p.value == phone for p in self.phones):
      print(f"Телефон {phone} уже існує.")
    else:
      try:
        validated_phone = Phone(phone)
        self.phones.append(validated_phone)
        print(f'Телефон {phone} додано.')
      except ValueError as e:
        print(f'Помилка {e}')

  def remove_phone(self, phone):
    found_phone = self.find_phone(phone)
    if found_phone:
      self.phones.remove(found_phone)
      print(f"Телефон {phone} видалено.")
      return True

    print(f"Телефон {phone} не знайдено.")
    return False


  def edit_phone(self, old_phone, new_phone):
    phone_to_edit = self.find_phone(old_phone)
    if not phone_to_edit:
      print(f"Телефон {old_phone} не знайдено.")
      return False

    try:
      validated_new_phone = Phone(new_phone)
      phone_to_edit.value = validated_new_phone.value
      print(f"Телефон {old_phone} змінено на {new_phone}.")
      return True

    except ValueError as e:
      print(f'Помилка {e}')
      return False
      

  def find_phone(self, phone):
    for p in self.phones:
      if p.value == phone:
        return p

    return None