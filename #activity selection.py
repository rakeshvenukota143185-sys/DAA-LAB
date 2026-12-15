def activity_selection(activity_list):
    activity_list.sort(key=lambda x:x[2])
    selected_activity=[activity_list[0][0]]
    finish_time=activity_list[0][2]
    for activity in activity_list[1:]:
        if activity[1]>=finish_time:
            selected_activity.append(activity[0])
            finish_time=activity[2]
            return selected_activity


activity_list=[('A1',2,4),('A2',3,5),('A3',1,3),('A4',5,7)]
print(activity_selection(activity_list))