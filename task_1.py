times_str_array = '1h 45m,360s,25m,30m 120s,2h 60s'

#Для удобочитаемости кода дадим константам говорящие имена и будем использовать их вместо числа 60
MINUTES_IN_HOUR = 60
SECONDS_IN_MINUTE = 60

#Cделаем функцию, которая будет возвращать количество минут из переданного в нее "кванта" времени
def get_seconds_form_time_quant(time_quant):
    if 'h' in time_quant:
        return int(time_quant.replace('h','')) * MINUTES_IN_HOUR
    if 'm' in time_quant:
        return int(time_quant.replace('m','')) 
    if 's' in time_quant:
        return int(time_quant.replace('s','')) // SECONDS_IN_MINUTE

number_minutes = 0

#Так как задача посчитать общее количество минут, то не будем заморачиваться 
#с вычислением количества минут отдельно по каждому отрезку, а побьем строку на список по запятой 
#и пробелу
for time_item in times_str_array.split(','):
    for time_quant in time_item.split():
        number_minutes+=get_seconds_form_time_quant(time_quant)

print(number_minutes)