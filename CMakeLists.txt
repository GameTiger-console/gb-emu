cmake_minimum_required(VERSION 3.13)
set(CMAKE_C_STANDARD 11)
set(CMAKE_CXX_STANDARD 17)
# The GameTiger SDK: the board, the engine, the list of games and the slot for programs
if(NOT EXISTS ${CMAKE_CURRENT_LIST_DIR}/sdk/gametiger.cmake)
    message(FATAL_ERROR "The submodule sdk is missing. Run: git submodule update --init sdk")
endif()
include(${CMAKE_CURRENT_LIST_DIR}/sdk/gametiger.cmake)
include($ENV{PICO_SDK_PATH}/external/pico_sdk_import.cmake)
project(gametiger_gameboy LANGUAGES C CXX ASM)
pico_sdk_init()

add_executable(gametiger_gameboy src/registry.cpp src/icons.cpp src/screens/gameboygames.cpp src/screens/gameboyscreen.cpp)
set_source_files_properties(src/registry.cpp src/icons.cpp src/screens/gameboygames.cpp src/screens/gameboyscreen.cpp PROPERTIES
    COMPILE_OPTIONS "-Wall;-Wextra;-Wno-unused-parameter")
target_include_directories(gametiger_gameboy PRIVATE src assets third_party)
gametiger_app(gametiger_gameboy)
# The table of the instructions of the emulator goes to the RAM
pico_add_linker_script_override_path(gametiger_gameboy ${CMAKE_CURRENT_LIST_DIR}/linker GLOB_FILES)
