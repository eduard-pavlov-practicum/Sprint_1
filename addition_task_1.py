types = {
    1: 'Блокирующий',
    2: 'Критический',
    3: 'Значительный',
    4: 'Незначительный',
    5: 'Тривиальный'
}
tickets = {
    1: ['API_45', 'API_76', 'E2E_4'],
    2: ['UI_19', 'API_65', 'API_76', 'E2E_45'],
    3: ['E2E_45', 'API_45', 'E2E_2'],
    4: ['E2E_9', 'API_76'],
    5: ['E2E_2', 'API_61']
}

def del_doubles():
    for i in sorted(tickets.keys(),reverse=True):
        for k in sorted(tickets.keys()):
            if k<i:
                for element in tickets[i]:
                    if element in tickets[k]:
                        tickets[i].remove(element)
del_doubles()

def get_tickets_by_type(types, tickets):
    tickets_by_type  = {}
    for key,value in tickets.items():
        tickets_by_type[types[key]] = value
    
    return tickets_by_type 

print(get_tickets_by_type(types, tickets))