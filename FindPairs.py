def find_pairs(arr, target):
    pairs = []
    
    seen_numbers = set()
    
    for num in arr:
        pair_with = target - num
        if pair_with in seen_numbers:
            pairs.append([min(num, pair_with), max(num, pair_with)])
            
        seen_numbers.add(num)
        
    pairs.sort()
    
    return pairs


arr = [1,2,3,4,5,6]
target = 6
pairs_found = find_pairs(arr, target)
print(pairs_found)

  
