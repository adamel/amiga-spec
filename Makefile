PWD = $(shell pwd)
DIST = epel-7-x86_64
MOCK = mock --resultdir=$(PWD)/RPMS
RPMBUILD = rpmbuild --define="_topdir $$PWD"

FD2PRAGMA_URL =
FD2PRAGMA_SRC =
FD2PRAGMA_SRPM =
FLEXCAT_URL = https://github.com/adtools/flexcat/archive/2.18/flexcat-2.18.tar.gz
FLEXCAT_SRC = SOURCES/flexcat-2.18.tar.gz
FLEXCAT_SRPM = SRPMS/flexcat-2.18-1.el7.centos.src.rpm
AMITOOLS_GIT = fdc4d32d6cb418088771733cc82c379cd10ef4c4
AMITOOLS_URL = https://github.com/cnvogelg/amitools/archive/${AMITOOLS_GIT}/amitools-${AMITOOLS_GIT}.tar.gz
AMITOOLS_SRC = SOURCES/amitools-${AMITOOLS_GIT}.tar.gz
AMITOOLS_SRPM = SRPMS/amitools-0.1_20170316_fdc4d32d-1.el7.centos.src.rpm
SFDC_GIT = ddebac90d27bc3361142c7c20cfd8b619ee7ed8c
SFDC_URL = https://github.com/adtools/sfdc/archive/${SFDC_GIT}/sfdc-${SFDC_GIT}.tar.gz
SFDC_SRC = SOURCES/sfdc-${SFDC_GIT}.tar.gz
SFDC_SRPM = SRPMS/sfdc-20170520_1.el7.centos.src.rpm
BINUTILS_GIT = 6c305f791194ccdddfc6850b08046e5701411b2b
BINUTILS_URL = https://github.com/cahirwpz/amigaos-binutils-2.9.1/archive/${BINUTILS_GIT}/amigaos-binutils-2.9.1-${BINUTILS_GIT}.tar.gz
BINUTILS_SRC = SOURCES/amigaos-binutils-2.9.1-${BINUTILS_GIT}.tar.gz
BINUTILS_SRPM = SRPMS/amigaos-m68k-binutils-2.9.1-20170520_2.el7.centos.src.rpm
GCC_GIT = eef13d1aba997f0f5ace10762bb6686b9fcb3c12
GCC_URL = https://github.com/cahirwpz/amigaos-gcc-2.95.3/archive/${GCC_GIT}/amigaos-gcc-2.95.3-${GCC_GIT}.tar.gz
GCC_SRC = SOURCES/amigaos-gcc-2.95.3-${GCC_GIT}.tar.gz
GCC_SRPM = SRPMS/amigaos-m68k-gcc-2.95.3-20170520_1.el7.centos.src.rpm
CROSS_URL = https://github.com/cahirwpz/amigaos-cross-toolchain/archive/7366ec9c00288a66baed6ad1d29f8efc554ab507/amigaos-cross-toolchain-7366ec9c00288a66baed6ad1d29f8efc554ab507.tar.gz
CROSS_SRC = SOURCES/amigaos-cross-toolchain-7366ec9c00288a66baed6ad1d29f8efc554ab507.tar.gz
CROSS_SRPM = SRPMS/amigaos-cross-toolchain-20170513_7366ec9c-1.el7.centos.src.rpm

SOURCES = \
	${AMITOOLS_SRC} \
	${FLEXCAT_SRC} \
	${SFDC_SRC} \
	${BINUTILS_SRC} \
	${GCC_SRC} \
	${CROSS_SRC}

SRPMS = \
	${FLEXCAT_SRPM} \
	${AMITOOLS_SRPM} \
	${SFDC_SRPM} \
	${BINUTILS_SRPM} \
	${GCC_SRPM} \
	${CROSS_SRPM}

all: verified.stamp
	@echo "All sources are downloaded, you can now run make build or make mockbuild"

mockbuild: verified.stamp
	for srpm in ${SRPMS}; do \
		${MOCK} -r ${DIST} $$srpm; \
	done

build: srpms
	for srpm in ${SRPMS}; do \
		${RPMBUILD} --rebuild -ba $$srpm; \
	done

srpms: ${SRPMS}

${FLEXCAT_SRPM}: SPECS/flexcat.spec verified.stamp 
	${RPMBUILD} -bs $<

${AMITOOLS_SRPM}: SPECS/amitools.spec verified.stamp 
	${RPMBUILD} -bs $<

${SFDC_SRPM}: SPECS/sfdc.spec verified.stamp 
	${RPMBUILD} -bs $<

${BINUTILS_SRPM}: SPECS/amigaos-m68k-binutils.spec verified.stamp 
	${RPMBUILD} -bs $<

${GCC_SRPM}: SPECS/amigaos-m68k-gcc.spec verified.stamp 
	${RPMBUILD} -bs $<

${CROSS_SRPM}: SPECS/amigaos-cross-toolchain.spec verified.stamp 
	${RPMBUILD} -bs $<

verified.stamp: ${SOURCES} sources.sha256
	sha256sum -c sources.sha256 && touch $@

download: ${SOURCES} sources.sha256
	sha256sum -c sources.sha256 && touch $@

$(FLEXCAT_SRC):
	wget $(FLEXCAT_URL) -O $@

$(AMITOOLS_SRC):
	wget $(AMITOOLS_URL) -O $@

$(SFDC_SRC):
	wget $(SFDC_URL) -O $@

$(BINUTILS_SRC):
	wget $(BINUTILS_URL) -O $@

$(GCC_SRC):
	wget $(GCC_URL) -O $@

$(CROSS_SRC):
	wget $(CROSS_URL) -O $@


clean:
	rm -f verified.stamp ${SRPMS}
	rm -rf RPMS

distclean: clean
	rm -f ${SOURCES}
