# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_garden_intro.py                                 :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: tny-onin <tny-onin@student.42antananari    +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/03/06 14:19:01 by tny-onin          #+#    #+#              #
#    Updated: 2026/03/06 14:33:11 by tny-onin         ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

def plant_information(name : str, height : int, age : int):
    print("Plant:", name)
    print("Height:", height,"cm")
    print("Age:", age, "days")

def main():
    print("=== Welcome to My Garden ===")
    plant_information("Rose", 15, 30)
    print()
    print("=== End of program ===")

if __name__ == "__main__":
    main()