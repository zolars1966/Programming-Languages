#include <iostream>


int main(){
	int x, y;
	y = (x = 1) + (x = 2) + (x = 3) + (x = 4);
	std::cout << x << " " << y;

	return 0;
}
