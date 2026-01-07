def length_converter(value,from_unit,final_unit):
    dict_with_units={
        'meter': 1,
        'kilometer':1000,
        'decimeter':0.1,
        'mile':1609.34,
        'foot':0.3048 
    }
    if from_unit.lower().split() not in dict_with_units or final_unit.lower().split() not in dict_with_units:
        raise ValueError('use other unit which we have available')
    value_in_meter=value*dict_with_units[from_unit]
    converted_value=value_in_meter/dict_with_units[final_unit]
    return converted_value
if __name__ == "__main__" :
    print("\n------------------Simple Unit converter---------------\n")
    b=float(input('enter a numeric value you want to convert :'))
    from_unit=input('from which unit you want to convert :')
    final_unit=input('to which unit you want to convert :')
    try:
        result=length_converter(b,from_unit,final_unit)
        print(f"your result is {result} which was converted from {from_unit} to {final_unit}")
    except ValueError as e:
        print(e)