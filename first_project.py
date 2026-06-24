import datetime

class OnlineSalesRegisterCollector:

    def __init__(self):
        self.__name_items = []
        self.__number_items = 0
        self.__item_price = {'чипсы': 50, 'кола': 100, 'печенье': 45, 'молоко': 55, 'кефир': 70}
        self.__tax_rate = {'чипсы': 20, 'кола': 20, 'печенье': 20, 'молоко': 10, 'кефир': 10}

#1. Напиши геттеры

    @property
    def name_items(self):
        return self.__name_items

    @property
    def number_items(self):
        return self.__number_items

#2. Добавь товар в чек

    def add_item_to_cheque(self, name):
        if not (1 < len(name) < 40):
            raise ValueError(f'Нельзя добавить товар, если в его названии нет символов или их больше 40')
        if name not in self.__item_price:
            raise NameError(f'Позиция отсутствует в товарном справочнике')
        self.__name_items.append(name)
        self.__number_items +=1

#3. Удали товар из чека

    def delete_item_from_check(self, name):
        if name not in self.__name_items:
            raise NameError(f'Позиция отсутствует в чеке')
        self.__name_items.remove(name)
        self.__number_items -=1

#4. Посчитай общую стоимость товаров

    def check_amount(self):
        total = []
        for item in self.__name_items:
            total.append(self.__item_price[item])
        if self.__number_items > 10:
            return sum(total) * 0,9
        return sum(total)
    
#5. Вычисли НДС для товаров со ставкой 20%

    def twenty_percent_tax_calculation(self):
        twenty_percent_tax = []
        total = []
        for item in self.__name_items:
            if self.__tax_rate[item] == 20:
                twenty_percent_tax.append(item)
        for item in twenty_percent_tax:
            total.append(self.__item_price[item])
        if len(self.__name_items) > 10:
            return sum(total) * 0.2 * 0.9
        return sum(total) * 0.2

#6. Вычисли НДС для товаров со ставкой 10%

    def ten_percent_tax_calculation(self):
        ten_percent_tax = []
        total = []
        for item in self.__name_items:
            if self.__tax_rate[item] == 10:
                ten_percent_tax.append(item)
        for item in ten_percent_tax:
            total.append(self.__item_price[item])
        if len(self.__name_items) > 10:
            return sum(total) * 0.1 * 0.9
        return sum(total) * 0.1

#7. Посчитай общую сумму налогов

    def total_tax(self):
        return self.twenty_percent_tax_calculation() + self.ten_percent_tax_calculation()
    
#8. Верни номер телефона покупателя
    @staticmethod
    def get_telephone_number(telephone_number):
        try:
            int(telephone_number)
        except ValueError:
            raise ValueError('Необходимо ввести цифры')
        
        if len(str(telephone_number)) != 10:
            raise ValueError('Необходимо ввести 10 цифр после "+7"')
        
        return f'+7{telephone_number}'