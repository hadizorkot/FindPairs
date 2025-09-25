def find_pairs(arr, target):
    pairs = []
    
    seen_numbers = set()
    
    for i in arr:
        pair_with = target - i
        if pair_with in seen_numbers:
            pairs.append([min(i, pair_with), max(i, pair_with)])
            
        seen_numbers.add(i)
        
    pairs.sort()
    
    return pairs


arr = [1,2,3,4,5,6]
target = 6
pairs_found = find_pairs(arr, target)
print(pairs_found)

  
