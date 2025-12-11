import random
import os
import sys


def read_question_bank(file_path):
	"""Read questions and answers from the question bank file.

	Expects alternating lines: question on one line, answer on the next.
	Returns a list of (question, answer) tuples, or None if file not found/failed.
	"""
	try:
		with open(file_path, 'r', encoding='utf-8') as f:
			lines = [line.rstrip('\n') for line in f]
	except FileNotFoundError:
		print(f"Error: File '{file_path}' not found.")
		return None
	except Exception as e:
		print(f"Error reading file: {e}")
		return None

	# Build pairs from consecutive non-empty lines; be forgiving with blank lines
	cleaned = [ln.strip() for ln in lines if ln.strip() != '']
	qa_pairs = []
	for i in range(0, len(cleaned), 2):
		if i + 1 < len(cleaned):
			q = cleaned[i]
			a = cleaned[i + 1]
			qa_pairs.append((q, a))

	return qa_pairs


def create_exam(qa_pairs, num_questions, output_file):
	"""Create an exam by randomly selecting question-answer pairs using random.randint.

	The selection is done without replacement up to the number of available pairs.
	"""
	total = len(qa_pairs)
	if num_questions > total:
		print(f"Warning: Requested {num_questions} questions but only {total} available.")
		num_questions = total

	selected_indices = set()
	# pick unique indices using randint
	while len(selected_indices) < num_questions:
		idx = random.randint(0, total - 1)
		selected_indices.add(idx)

	selected = [qa_pairs[i] for i in selected_indices]

	try:
		# Ensure parent directory exists
		out_dir = os.path.dirname(output_file)
		if out_dir:
			os.makedirs(out_dir, exist_ok=True)

		with open(output_file, 'w', encoding='utf-8') as f:
			for i, (q, a) in enumerate(selected, start=1):
				f.write(f"Question {i}: {q}\n")
				f.write(f"Answer {i}: {a}\n")
				f.write('\n')
		return True
	except Exception as e:
		print(f"Error writing to file: {e}")
		return False


def ask_yes_no(prompt):
	while True:
		resp = input(prompt + " ").strip().lower()
		if resp in ('yes', 'y'):
			return True
		if resp in ('no', 'n'):
			return False
		print("Please answer Yes or No.")


def main():
	print("Welcome to professor assistant version 1.0.")
	professor_name = input("Please Enter Your Name: ").strip()
	print(f"Hello Professor. {professor_name}, I am here to help you create exams from a question bank.")

	while True:
		proceed = input("Do you want me to help you create an exam (Yes to proceed | No to quit the program)? ").strip().lower()
		if proceed in ('no', 'n'):
			print(f"Thank you professor {professor_name}, Have a good day!")
			break
		if proceed in ('yes', 'y'):
			# ask for question bank path
			qb_path = input("Please Enter the Path to the Question Bank. ").strip()
			qa_pairs = read_question_bank(qb_path)
			if qa_pairs is None:
				# failed to read, ask again
				continue
			if len(qa_pairs) == 0:
				print("Error: Question bank is empty or improperly formatted.")
				continue

			print("Yes, indeed the path you provided includes questions and answers.")

			# number of questions
			while True:
				try:
					num_q = int(input("How many question-answer pairs do you want to include in your exam? ").strip())
					if num_q <= 0:
						print("Please enter a positive number.")
						continue
					break
				except ValueError:
					print("Please enter a valid number.")

			output_file = input("Where do you want to save your exam? ").strip()
			success = create_exam(qa_pairs, num_q, output_file)
			if success:
				print(f"Congratulations Professor {professor_name}. Your exam is created and saved in {output_file}.")
			else:
				print("Failed to create exam. Please try again.")

			# ask to create another
			again = input("Do you want me to help you create another exam (Yes to proceed | No to quit the program)? ").strip().lower()
			if again in ('no', 'n'):
				print(f"Thank you professor {professor_name}, Have a good day!")
				break
			else:
				continue
		else:
			print("Please answer 'Yes' or 'No'.")


if __name__ == '__main__':
	try:
		main()
	except KeyboardInterrupt:
		print('\nInterrupted. Exiting.')
		sys.exit(0)

