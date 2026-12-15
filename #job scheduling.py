def job_shedule(jobs):
    jobs.sort(key=lambda x:x[2],reverse=True)
    n = len(jobs)
    max_deadline = max(job[1] for job in jobs)
    job_Array = [-1]*max_deadline
    for job_id,deadline,profit in jobs:
        for slots in range(max_deadline-1,-1,-1):
            if(job_Array[slots] == -1):
                job_Array[slots] = job_id
                break
    return job_Array


job = [('j1',3,30),('j2',1,20),('j3',2,20),('j4',3,90),('j5',2,60)]
print(job_shedule(job))