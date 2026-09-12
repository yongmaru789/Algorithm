def solution(phone_book):
    phone_set = set(phone_book)
        
    for num in phone_book:
        pre = ""
        for n in num:
            pre += n
            
            if pre in phone_set and pre != num:
                return False
            
    return True