from dataclasses import dataclass, field
from typing import Dict, List, Set


@dataclass
class Student:
    student_id: str
    name: str
    enrolled_courses: Set[str] = field(default_factory=set)


@dataclass
class Course:
    course_code: str
    name: str
    difficulty_weight: int = 1 
    enrolled_students: Set[str] = field(default_factory=set)

    @property
    def student_count(self) -> int:
        return len(self.enrolled_students)


@dataclass
class Hall:
    hall_id: str
    name: str
    capacity: int


@dataclass
class Proctor:
    proctor_id: str
    name: str
    unavailable_days: Set[str] = field(default_factory=set)


@dataclass(frozen=True)
class TimeSlot:
    day_index: int
    date_str: str
    period: int


@dataclass
class ScheduledExam:
    course_code: str
    time_slot: TimeSlot
    allocated_halls: List[str] = field(default_factory=list)
    allocated_proctors: List[str] = field(default_factory=list)
    student_hall_map: Dict[str, str] = field(default_factory=dict)