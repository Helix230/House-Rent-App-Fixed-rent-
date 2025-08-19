# House Rent App

def intro():
    print('\n□ House Rent App')
    print('----------------')
    print('1. Add House')
    print('2. View House(s)')
    print('3. Rent House')
    print('4. Remove House')
    print('5. Exit')
    return

houses = []


# main programme
while True:
    intro()
    choose = input('Choose an option: ')
    
    # condition 1 - Add House
    if choose == '1':
        owner = input("Enter owner's name: ")
        ip = input('Enter IPn: ')
        
        dict_house = {
            'Owner': owner,
            'IPn': ip,
            'Rent': '2000rs'
        }
        houses.append(dict_house)
        print('✅ House added.\n')

    # condition 2 - View Houses
    elif choose == '2':
        if not houses:
            print('⚠️ No houses running currently. Please check back soon.\n')
        else:
            print('🏠 Running house(s):\n')
            for h in houses:
                print(f"Owner: {h['Owner']}, IP: {h['IPn']}, Rent: {h['Rent']}")
            print()

    # condition 3 - Rent House
    elif choose == '3':
        if not houses:
            print("⚠️ No houses available to rent.\n")
        else:
            take_name = input("Enter Owner's name: ")
            found = False
            for h in houses:
                if take_name == h['Owner']:
                    found = True
                    take_rent = input('Payable rent is 2000rs. Please pay the whole.\n: ')
                    if take_rent == '2000' or take_rent.lower() == '2000rs':
                        print('💰 Payment done.')
                    else:
                        print('⚠️ Payment is insufficient, extra, or invalid. Please pay correctly.')
                    break
            if not found:
                print("❌ No house is running associated with the given owner's name. Check if the name is correct.")

    # condition 4 - Remove House
    elif choose == '4':
        if not houses:
            print('⚠️ No data available.\n')
        else:
            print('🏠 House(s) running currently:')
            for h in houses:
                print(f"Owner: {h['Owner']}, IP: {h['IPn']}, Rent: {h['Rent']}")
            
            remove = input('Enter the owner name to remove: ')
            
            found = False
            for r in houses[:]:   # copy list for safe removal
                if remove == r['Owner']:
                    houses.remove(r)
                    print(f"✅ House of {remove} removed.\n")
                    found = True
                    break
            if not found:
                print("❌ Owner not found. Please enter correctly.\n")

    # condition 5 - Exit
    elif choose == '5':
        print('👋 Quitting...')
        break

    else:
        print("⚠️ Invalid option. Please choose again.\n")