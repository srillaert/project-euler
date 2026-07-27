use std::fs;

pub fn read_file(file_name: &str) -> Vec<usize> {
	let content: String = fs::read_to_string(file_name).expect("Failed to read file");
	let array: Vec<usize> = content
		.split(|c| c == ',' || c == '\n')
		.filter(|s| !s.is_empty()) // in case of trailing newlines
		.map(|w| w.parse().expect("Unable to parse integer"))
		.collect();
	array
}