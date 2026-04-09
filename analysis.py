import numpy as np 
from data import marks,subjects
from utils import get_grade

def analyze_student(marks):
    avg = np.mean(marks,axis=1)
    total = np.sum(marks,axis=1)
    grades = [get_grade(a) for a in avg]
    topper = np.argmax(total)

    return avg,total,grades,topper

def subject_marks(marks):
    subject_avg = np.mean(marks,axis=0)
    subject_max =np.max(marks,axis=0)

    return subject_avg,subject_max

def top_n_students(total,n=5):
    return np.argsort(-total)[:n]

def pass_failed_count(avg):
    passed  = np.sum(avg >= 50)
    failed = np.sum(avg < 40 )
    return passed ,failed 
