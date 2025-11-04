from collections import UserDict

class AddressBook(UserDict):

  def add_record(self, record):
    if record.name.value in self.data:
      print(f'Такий контакт вже існує')
      return False

    else:
      self.data[record.name.value] = record
      return True

  def find(self, name):
    record = self.data.get(name)
    if record is None:
      print(f'Запису {name} не знайдено')

    return record

  def delete(self, name):
    if self.data.pop(name, None):
      print(f'Контакт {name} видалено.')
      return True

    print(f'Контакт {name} не знайдено.')
    return False