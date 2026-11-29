# Algorithm Collection and Pseudocode

## 1. Student Registration
**Algorithm**
1. Start.
2. Read roll number, name, age, marks and attendance.
3. Check that roll number and name are not blank.
4. Check that roll number is unique.
5. Validate age, every mark and attendance range.
6. If invalid, display an error; otherwise create and append the record.
7. Save records to JSON.
8. Stop.

**Pseudocode**
```
BEGIN
  INPUT roll_no, name, age, marks, attendance
  IF roll_no or name is blank THEN DISPLAY error
  ELSE IF roll_no already exists THEN DISPLAY duplicate error
  ELSE IF age not in 1..120 OR any mark not in 0..100
          OR attendance not in 0..100 THEN DISPLAY validation error
  ELSE
      CREATE student record
      APPEND record to students
      SAVE students to file
      DISPLAY success
  END IF
END
```

## 2. Student Search
```
BEGIN
  INPUT target_roll
  FOR each student in records
    IF student.roll_no matches target_roll (case-insensitive)
      DISPLAY student report
      STOP SEARCH
    END IF
  END FOR
  DISPLAY not found
END
```

## 3. Update Record
```
BEGIN
  INPUT target_roll
  FIND student
  IF not found THEN DISPLAY error
  ELSE
    INPUT any replacement fields (blank means keep current)
    VALIDATE supplied values
    UPDATE supplied fields
    SAVE records
    DISPLAY success
  END IF
END
```

## 4. Delete Record
```
BEGIN
  INPUT target_roll
  FIND student
  IF not found THEN DISPLAY error
  ELSE REMOVE student
       SAVE records
       DISPLAY deleted confirmation
  END IF
END
```

## 5. Average and Grade
```
BEGIN
  INPUT marks
  total = SUM(marks)
  average = total / COUNT(marks)
  IF average >= 90 grade = A+
  ELSE IF average >= 80 grade = A
  ELSE IF average >= 70 grade = B
  ELSE IF average >= 60 grade = C
  ELSE IF average >= 50 grade = D
  ELSE grade = F
  DISPLAY average and grade
END
```

## 6. Save Data
```
BEGIN
  OPEN JSON file in write mode
  WRITE complete student list in JSON format
  CLOSE file
  DISPLAY saved confirmation
END
```

## 7. Load Data
```
BEGIN
  TRY to open JSON file
  READ and parse records
  IF file is missing THEN use empty list
  IF JSON is invalid THEN report data error
  RETURN records
END
```

## 8. Generate Report Card
```
BEGIN
  INPUT or select student
  CALCULATE average from marks
  DETERMINE grade using grade scale
  READ attendance
  DISPLAY roll number, name, age, marks, average, grade, attendance
END
```

## Grade scale assumption
A+ = 90–100; A = 80–89.99; B = 70–79.99; C = 60–69.99; D = 50–59.99; F = below 50. The assignment asks for grade generation but does not specify grade thresholds; this scale is an explicit, editable assumption.
