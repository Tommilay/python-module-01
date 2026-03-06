# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_plant_growth.py                                 :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: tny-onin <tny-onin@student.42antananari    +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/03/06 14:58:41 by tny-onin          #+#    #+#              #
#    Updated: 2026/03/06 17:37:59 by tny-onin         ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

class Plant:
    def __init__(self, name, height, age):
        self.name = name
        self.height = height
        self.age = age

    def print_plant(self):
        print(self.name+":",f"{self.height}cm,",self.age,"days old")
        
    def grow(self, days: int):
        for d in range(days):
            self.height += 1
        self.age += days
            
    def age(self, days):
            self.age += days

def main():
    plant = Plant("rose", 15, 20)
    print("==== Day 1 ====")
    plant.print_plant()
    plant.grow(6)
    print("==== Day 2 ====")
    plant.print_plant()

if __name__ == "__main__":
    main()    
