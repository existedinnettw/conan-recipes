import os

from conan import ConanFile
from conan.tools.build import check_min_cppstd
from conan.tools.files import apply_conandata_patches, copy, export_conandata_patches, get
from conan.tools.layout import basic_layout


class LvConan(ConanFile):
    name = "lv"
    description = "Header-only C++20 bindings for LVGL"
    license = "AGPL-3.0-only"
    url = "https://github.com/existedinnettw/conan-recipes"
    homepage = "https://github.com/aptumfr/lv"
    topics = ("lvgl", "gui", "embedded", "header-only")
    package_type = "header-library"

    settings = "os", "arch", "compiler", "build_type"
    exports_sources = "lv-cxx-standard.cmake"
    no_copy_source = True

    def export_sources(self):
        export_conandata_patches(self)

    def requirements(self):
        self.requires("lvgl/9.6.0", transitive_headers=True, transitive_libs=True)

    def validate(self):
        check_min_cppstd(self, 20)

    def package_id(self):
        self.info.clear()

    def layout(self):
        basic_layout(self, src_folder="src")

    def source(self):
        get(self, **self.conan_data["sources"][self.version], strip_root=True)
        apply_conandata_patches(self)

    def package(self):
        copy(self, "LICENSE", self.source_folder, os.path.join(self.package_folder, "licenses"))
        copy(self, "*.hpp", os.path.join(self.source_folder, "include"),
             os.path.join(self.package_folder, "include"))
        copy(self, "lv-cxx-standard.cmake", self.export_sources_folder,
             os.path.join(self.package_folder, "cmake"))

    def package_info(self):
        self.cpp_info.set_property("cmake_file_name", "lv")
        self.cpp_info.set_property("cmake_target_name", "lv::lv")
        self.cpp_info.set_property("cmake_build_modules", ["cmake/lv-cxx-standard.cmake"])
        self.cpp_info.bindirs = []
        self.cpp_info.libdirs = []
        self.cpp_info.requires = ["lvgl::lvgl_core"]
