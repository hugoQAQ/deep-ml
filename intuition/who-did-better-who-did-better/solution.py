def standout(score, class_scores):
    # score: one student's mark
    # class_scores: every mark in their class, theirs included
    # return how unusual it is: 0 = average, positive = above
    n = len(class_scores)
    mean = sum(class_scores)/n
    
    var = 0 
    for s in class_scores: 
        var += (s-mean)**2 
    var /= n 
    std = var**0.5 
    return (score-mean)/std
