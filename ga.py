import numpy as np
import random
from typing import List, Tuple, Optional

class GeneticAlgorithm:
    def __init__(
        self,
        pop_size: int,      # Population size
        generations: int,   # Number of generations for the algorithm
        mutation_rate: float,  # Gene mutation rate
        crossover_rate: float,  # Gene crossover rate
        tournament_size: int,  # Tournament size for selection
        elitism: bool,         # Whether to apply elitism strategy
        random_seed: Optional[int],  # Random seed for reproducibility
    ):
        # Students need to set the algorithm parameters  
        self.pop_size = pop_size
        self.generations = generations
        self.mutation_rate = mutation_rate
        self.crossover_rate = crossover_rate
        self.tournament_size = tournament_size
        self.elitism = elitism

        if random_seed is not None:
            random.seed(random_seed)
            np.random.seed(random_seed)

    def _init_population(self, M: int, N: int) -> List[List[int]]:
        """
        Initialize the population and generate random individuals, ensuring that every student is assigned at least one task.
        :param M: Number of students
        :param N: Number of tasks
        :return: Initialized population
        """
        # TODO: Initialize individuals based on the number of students M and number of tasks N
        population = []
        for _ in range(self.pop_size):
            individual = [-1] * N  
            
            task_indices = list(range(N))
            random.shuffle(task_indices) 
            
            for task_to_assign in range(N):
                individual[task_to_assign] = random.randint(0, M-1)
            

            population.append(individual)
        
        return population

    def _fitness(self, individual: List[int], student_times: np.ndarray) -> float:
        """
        Fitness function: calculate the fitness value of an individual.
        :param individual: Individual
        :param student_times: Time required for each student to complete each task
        :return: Fitness value
        """
        # TODO: Design a fitness function to compute the fitness value of the allocation plan
        total_time = 0
        student_task_count = [0] * len(student_times)

        for task_idx, student_idx in enumerate(individual):
            total_time += student_times[student_idx][task_idx]
            student_task_count[student_idx] += 1

        if any(count == 0 for count in student_task_count):
            total_time += 10000

        return total_time

    def _selection(self, population: List[List[int]], fitness_scores: List[float]) -> List[int]:
        """
        Use tournament selection to choose parents for crossover.
        :param population: Current population
        :param fitness_scores: Fitness scores for each individual
        :return: Selected parent
        """
        # TODO: Use tournament selection to choose parents based on fitness scores
        tournament = random.sample(list(enumerate(population)), self.tournament_size)
        winner = min(tournament, key=lambda x: fitness_scores[x[0]])
        return winner[1]

    def _crossover(self, parent1: List[int], parent2: List[int], M: int) -> Tuple[List[int], List[int]]:
        """
        Crossover: generate two offspring from two parents.
        :param parent1: Parent 1
        :param parent2: Parent 2
        :param M: Number of students
        :return: Generated offspring
        """
        # TODO: Complete the crossover operation to generate two offspring
        if random.random() < self.crossover_rate:
            point = random.randint(1, len(parent1) - 1)
            offspring1 = parent1[:point] + parent2[point:]
            offspring2 = parent2[:point] + parent1[point:]
        else:
            offspring1, offspring2 = parent1[:], parent2[:]
        
        return offspring1, offspring2

    def _mutate(self, individual: List[int], M: int) -> List[int]:
        """
        Mutation operation: randomly change some genes (task assignments) of the individual.
        :param individual: Individual
        :param M: Number of students
        :return: Mutated individual
        """
        # TODO: Implement the mutation operation to randomly modify genes
        for task in range(len(individual)):
            if random.random() < self.mutation_rate:
                individual[task] = random.randint(0, M-1)
        return individual

    def __call__(self, M: int, N: int, student_times: np.ndarray) -> Tuple[List[int], int]:
        """
        Execute the genetic algorithm and return the optimal solution (allocation plan) and its total time cost.
        :param M: Number of students
        :param N: Number of tasks
        :param student_times: Time required for each student to complete each task
        :return: Optimal allocation plan and total time cost
        """
        # TODO: Complete the genetic algorithm process, including initialization, selection, crossover, mutation, and elitism strategy
        population = self._init_population(M, N)

        best_individual = None
        best_fitness = float('inf')

        for generation in range(self.generations):
            fitness_scores = [self._fitness(individual, student_times) for individual in population]

            for i, score in enumerate(fitness_scores):
                if score < best_fitness:
                    best_fitness = score
                    best_individual = population[i]

            new_population = []

            if self.elitism:
                new_population.append(best_individual)

            while len(new_population) < self.pop_size:
                parent1 = self._selection(population, fitness_scores)
                parent2 = self._selection(population, fitness_scores)

                offspring1, offspring2 = self._crossover(parent1, parent2, M)

                offspring1 = self._mutate(offspring1, M)
                offspring2 = self._mutate(offspring2, M)

                new_population.extend([offspring1, offspring2])

            population = new_population[:self.pop_size] 

        return best_individual, int(best_fitness)


if __name__ == "__main__":
    def write_output_to_file(problem_num: int, total_time: int, filename: str = "results.txt") -> None:
        """
        Write results to a file and check if the format is correct.
        """
        print(f"Problem {problem_num}: Total time = {total_time}")

        if not isinstance(total_time, int) :
            raise ValueError(f"Invalid format for problem {problem_num}. Total time should be an integer.")
        
        with open(filename, 'a') as file:
            file.write(f"Total time = {total_time}\n")

    # TODO: Define multiple test problems based on the examples and solve them using the genetic algorithm
    # Example problem 1 (define multiple problems based on the given example format)
    # M, N = 2, 3
    # student_times = [[3, 8, 6],
    #                  [5, 2, 7]]
    M1, N1 = 2, 3
    cost1 = np.array([[3, 2, 4],
                    [4, 3, 2]])

    M2, N2 = 4, 4
    cost2 = np.array([[5, 6, 7, 4],  
                    [4, 5, 6, 3],
                    [6, 4, 5, 2],
                    [3, 2, 4, 5]]) 

    M3, N3 = 8, 9
    cost3 = np.array( [[90, 100, 60, 5, 50, 1, 100, 80, 70],
                                [100, 5, 90, 100, 50, 70, 60, 90, 100],
                                [50, 1, 100, 70, 90, 60, 80, 100, 4],
                                [60, 100, 1, 80, 70, 90, 100, 50, 100],
                                [70, 90, 50, 100, 100, 4, 1, 60, 80],
                                [100, 60, 100, 90, 80, 5, 70, 100, 50],
                                [100, 4, 80, 100, 90, 70, 50, 1, 60],
                                [1, 90, 100, 50, 60, 80, 100, 70, 5]])
    M4, N4 = 3, 3
    cost4 = np.array([[2, 5, 6],  
                    [4, 3, 5],
                    [5, 6, 2]])
    
    M5, N5 = 4, 4
    cost5 = np.array([[4, 6, 1, 5],  
                    [9, 6, 2, 1],
                    [6, 5, 3, 9],
                    [2, 2, 5, 4]])
    
    M6, N6 = 4, 4
    cost6 = np.array([[5, 4, 6, 7],  
                    [8, 3, 4, 6],
                    [6, 7, 3, 8],
                    [7, 8, 9, 2]])
    
    M7, N7 = 4, 4
    cost7 = np.array([[4, 7, 9, 9],  
                    [6, 3, 7, 7],
                    [8, 6, 2, 6],
                    [7, 8, 8, 3]])
    
    M8, N8 = 5, 5
    cost8 = np.array([[8, 8, 24, 24, 24],  
                    [6, 18, 6, 18, 18],
                    [30, 10, 30, 10, 30],
                    [21, 21, 21, 7, 7],
                    [27, 27, 9, 27, 9]])
    
    M9, N9 = 5, 5
    cost9 = np.array([[10, 10, 100, 100, 100],  
                  [12, 100, 100, 12, 12],     
                  [100, 15, 15, 100, 100], 
                  [100, 100, 11, 11, 100],  
                  [14, 100, 100, 14, 14]])
    
    M10, N10 = 9, 10
    cost10 = np.array([[1, 90, 100, 50, 70, 20, 100, 60, 80, 90],
                        [100, 10, 1, 100, 60, 80, 70, 100, 50, 90],
                        [90, 50, 70, 1, 100, 100, 60, 90, 80, 100],
                        [70, 100, 90, 5, 10, 60, 100, 80, 90, 50],
                        [50, 100, 100, 90, 20, 4, 80, 70, 60, 100],
                        [100, 5, 80, 70, 90, 100, 4, 50, 1, 60],
                        [90, 60, 50, 4, 100, 90, 100, 5, 10, 80],
                        [100, 70, 90, 100, 4, 60, 1, 90, 100, 5],
                        [80, 100, 5, 60, 50, 90, 70, 100, 4, 1]])

    problems = [
        (M1, N1, cost1),
        (M2, N2, cost2),
        (M3, N3, cost3),
        (M4, N4, cost4),
        (M5, N5, cost5),
        (M6, N6, cost6),
        (M7, N7, cost7),
        (M8, N8, cost8),
        (M9, N9, cost9),
        (M10, N10, cost10),
    ]

    # Example for GA execution:
    # TODO: Please set the parameters for the genetic algorithm
    ga = GeneticAlgorithm(
        pop_size=50,
        generations=1500,
        mutation_rate=0.1,
        crossover_rate=0.7,
        tournament_size=3,
        elitism=True,
        random_seed=42
    )

    # Solve each problem and immediately write the results to the file
    for i, (M, N, student_times) in enumerate(problems, 1):
        best_allocation, total_time = ga(M=M, N=N, student_times=student_times)
        write_output_to_file(i, total_time)

    print("Results have been written to results.txt")
