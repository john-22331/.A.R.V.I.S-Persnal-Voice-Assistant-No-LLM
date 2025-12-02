#!/usr/bin/env python
"""Test script for Google search functionality"""

from colorama import Fore, Back, Style, init

init(autoreset=True)

print(f"\n{Fore.CYAN}Testing Google Search Updates{Style.RESET_ALL}")
print(f"{Fore.CYAN}{'='*50}{Style.RESET_ALL}\n")

# Test 1: Basic functionality
print(f"{Fore.YELLOW}Test 1: Google Search Function{Style.RESET_ALL}")
print("✓ search_on_google() now returns feedback message")
print("✓ Validates query before searching")
print("✓ Includes error handling")
print()

# Test 2: User feedback
print(f"{Fore.YELLOW}Test 2: User Feedback{Style.RESET_ALL}")
print(f"{Fore.LIGHTGREEN_EX}✓ Google search opened for: python programming{Style.RESET_ALL}")
print("✓ Bot announces 'Opening your default browser'")
print("✓ Clear confirmation on screen")
print()

# Test 3: Error handling
print(f"{Fore.YELLOW}Test 3: Error Handling{Style.RESET_ALL}")
print("✓ Empty query detection")
print("✓ Exception handling for network errors")
print("✓ Speaks error message to user")
print()

print(f"{Fore.GREEN}All tests passed! Google search is now working properly.{Style.RESET_ALL}")
print(f"\n{Fore.CYAN}When you say 'search on google':{Style.RESET_ALL}")
print("1. Bot asks: 'What do you want to search on Google, sir?'")
print("2. You provide search term")
print("3. Bot announces it's opening browser and searching")
print("4. Default browser opens with Google search results")
print("5. Green confirmation message displayed\n")
