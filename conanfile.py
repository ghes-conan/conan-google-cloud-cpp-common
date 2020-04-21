from conans import ConanFile, CMake, tools
import os

class GoogleCloudCPPCommonConan(ConanFile):
    name = "google_cloud_cpp_common"
    version = "0.25.0"
    url = "https://github.com/googleapis/google-cloud-cpp-common"
    homepage = "https://github.com/googleapis/google-cloud-cpp-common"
    settings = "os", "compiler", "build_type", "arch"
    generators = (
        "cmake",
        "cmake_paths"
    )
    license = "BSD"
    description = "Google Cloud Client Library for C++"
    requires = ()
    exports = ["CMakeLists.txt"]
    options = {"fPIC": [True, False]}
    default_options = {"fPIC": False}

    _build_subfolder = "build_subfolder"

    def requirements(self):
        self.requires.add("grpc/1.24.3@{}/{}".format(self.user, self.channel))
        self.requires.add("crc32c/1.0.6@{}/{}".format(self.user, self.channel))
        self.requires.add("curl/7.64.1@{}/{}".format(self.user, self.channel))
        self.requires.add("protobuf/3.9.1@bincrafters/stable")
        self.requires.add("protoc_installer/3.9.1@bincrafters/stable")
        self.requires.add("OpenSSL/1.1.1@{}/{}".format(self.user, self.channel))
        self.requires.add("googleapis/0.2.1@{}/{}".format(self.user, self.channel))

    def source(self):
        self.run("git clone git@github.vaticlabs.net:anthony/google-cloud-cpp-common.git")
        self.run("cd google-cloud-cpp-common && git checkout v{} && cd ..".format(self.version))
        cmake_path = os.path.join("google-cloud-cpp-common", "google", "cloud", "CMakeLists.txt")
        tools.replace_in_file(cmake_path, "add_subdirectory(samples)", "")


    # https://docs.conan.io/en/latest/howtos/cmake_install.html#reuse-cmake-install
    def _configure_cmake(self):
        cmake = CMake(self)
        if self.options["fPIC"]:
            cmake.definitions["CMAKE_POSITION_INDEPENDENT_CODE"] = True
        cmake.definitions["BUILD_TESTING"] = False
        cmake.configure()
        return cmake

    def build(self):
        cmake = self._configure_cmake()
        #cmake.build(target="google_cloud_cpp_common")

    def package(self):
        cmake = self._configure_cmake()
        cmake.install()

    def package_info(self):
        self.cpp_info.libs = ["google_cloud_cpp_common", "google_cloud_cpp_grpc_utils"]
