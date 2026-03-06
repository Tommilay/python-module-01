# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_garden_data.py                                  :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: tny-onin <tny-onin@student.42antananari    +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/03/06 14:35:49 by tny-onin          #+#    #+#              #
#    Updated: 2026/03/06 15:28:36 by tny-onin         ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

class plant:
    def __init__(self, name, height, age):
        self.name = name
        self.height = height
        self.age = age

    def print_plant(self):
        print(self.name+":",self.height,"cm",self.age,"days old")

def main():
    print("=== Welcome to My Garden ===")
    p1 = plant("Rose", 25, 30)
    p2 = plant("Sunflower", 80, 45)
    p3 = plant("Cactus", 15, 120)
    data = [p1, p2, p3]
    for X in data:
        X.print_plant()

if __name__ == "__main__":
    main()