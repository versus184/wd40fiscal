# MetaLinks.json

```
{
  "instance": {
    "wdfc-20201012x8k.htm": {
      "axisCustom": 0,
      "axisStandard": 0,
      "contextCount": 1,
      "dts": {
        "definitionLink": {
          "remote": [
            "http://xbrl.fasb.org/us-gaap/2019/elts/us-gaap-eedm-def-2019-01-31.xml",
            "http://xbrl.fasb.org/srt/2019/elts/srt-eedm1-def-2019-01-31.xml"
          ]
        },
        "inline": {
          "local": [
            "wdfc-20201012x8k.htm"
          ]
        },
        "labelLink": {
          "local": [
            "wdfc-20201012_lab.xml"
          ],
          "remote": [
            "https://xbrl.sec.gov/dei/2019/dei-doc-2019-01-31.xml"
          ]
        },
        "presentationLink": {
          "local": [
            "wdfc-20201012_pre.xml"
          ]
        },
        "referenceLink": {
          "remote": [
            "https://xbrl.sec.gov/dei/2019/dei-ref-2019-01-31.xml"
          ]
        },
        "schema": {
          "local": [
            "wdfc-20201012.xsd"
          ],
          "remote": [
            "http://www.xbrl.org/2003/xbrl-instance-2003-12-31.xsd",
            "http://www.xbrl.org/2003/xbrl-linkbase-2003-12-31.xsd",
            "http://www.xbrl.org/2003/xl-2003-12-31.xsd",
            "http://www.xbrl.org/2003/xlink-2003-12-31.xsd",
            "http://www.xbrl.org/2005/xbrldt-2005.xsd",
            "https://xbrl.sec.gov/dei/2019/dei-2019-01-31.xsd",
            "http://www.xbrl.org/dtr/type/nonNumeric-2009-12-16.xsd",
            "http://www.xbrl.org/dtr/type/numeric-2009-12-16.xsd",
            "http://xbrl.fasb.org/us-gaap/2019/elts/us-gaap-2019-01-31.xsd",
            "http://xbrl.fasb.org/us-gaap/2019/elts/us-roles-2019-01-31.xsd",
            "http://xbrl.fasb.org/srt/2019/elts/srt-2019-01-31.xsd",
            "http://www.xbrl.org/2006/ref-2006-02-27.xsd",
            "http://xbrl.fasb.org/srt/2019/elts/srt-types-2019-01-31.xsd",
            "http://xbrl.fasb.org/srt/2019/elts/srt-roles-2019-01-31.xsd",
            "https://xbrl.sec.gov/country/2017/country-2017-01-31.xsd",
            "http://xbrl.fasb.org/us-gaap/2019/elts/us-types-2019-01-31.xsd",
            "http://www.xbrl.org/lrr/role/deprecated-2009-12-16.xsd"
          ]
        }
      },
      "elementCount": 23,
      "entityCount": 1,
      "hidden": {
        "http://xbrl.sec.gov/dei/2019-01-31": 2,
        "total": 2
      },
      "keyCustom": 0,
      "keyStandard": 95,
      "memberCustom": 0,
      "memberStandard": 0,
      "report": {
        "R1": {
          "firstAnchor": {
            "ancestors": [
              "h2",
              "div",
              "body",
              "html"
            ],
            "baseRef": "wdfc-20201012x8k.htm",
            "contextRef": "Duration_10_12_2020_To_10_12_2020",
            "decimals": null,
            "first": true,
            "lang": "en-US",
            "name": "dei:DocumentType",
            "reportCount": 1,
            "unique": true,
            "unitRef": null,
            "xsiNil": "false"
          },
          "groupType": "document",
          "isDefault": "true",
          "longName": "00090 - Document - Document And Entity Information",
          "role": "http://www.sec.gov/role/DocumentDocumentAndEntityInformation",
          "shortName": "Document And Entity Information",
          "subGroupType": "",
          "uniqueAnchor": {
            "ancestors": [
              "h2",
              "div",
              "body",
              "html"
            ],
            "baseRef": "wdfc-20201012x8k.htm",
            "contextRef": "Duration_10_12_2020_To_10_12_2020",
            "decimals": null,
            "first": true,
            "lang": "en-US",
            "name": "dei:DocumentType",
            "reportCount": 1,
            "unique": true,
            "unitRef": null,
            "xsiNil": "false"
          }
        }
      },
      "segmentCount": 0,
      "tag": {
        "dei_AmendmentFlag": {
          "auth_ref": [],
          "lang": {
            "en-US": {
              "role": {
                "documentation": "Boolean flag that is true when the XBRL content amends previously-filed or accepted submission.",
                "label": "Amendment Flag"
              }
            }
          },
          "localname": "AmendmentFlag",
          "nsuri": "http://xbrl.sec.gov/dei/2019-01-31",
          "presentation": [
            "http://www.sec.gov/role/DocumentDocumentAndEntityInformation"
          ],
          "xbrltype": "booleanItemType"
        },
        "dei_CityAreaCode": {
          "auth_ref": [],
          "lang": {
            "en-US": {
              "role": {
                "documentation": "Area code of city",
                "label": "City Area Code"
              }
            }
          },
          "localname": "CityAreaCode",
          "nsuri": "http://xbrl.sec.gov/dei/2019-01-31",
          "presentation": [
            "http://www.sec.gov/role/DocumentDocumentAndEntityInformation"
          ],
          "xbrltype": "normalizedStringItemType"
        },
        "dei_CoverAbstract": {
          "auth_ref": [],
          "lang": {
            "en-US": {
              "role": {
                "documentation": "Cover page.",
                "label": "Document And Entity Information [Abstract]"
              }
            }
          },
          "localname": "CoverAbstract",
          "nsuri": "http://xbrl.sec.gov/dei/2019-01-31",
          "xbrltype": "stringItemType"
        },
        "dei_DocumentPeriodEndDate": {
          "auth_ref": [],
          "lang": {
            "en-US": {
              "role": {
                "documentation": "The end date of the period reflected on the cover page if a periodic report. For all other reports and registration statements containing historical data, it is the date up through which that historical data is presented.  If there is no historical data in the report, use the filing date. The format of the date is CCYY-MM-DD.",
                "label": "Document Period End Date",
                "terseLabel": "Document Period End Date"
              }
            }
          },
          "localname": "DocumentPeriodEndDate",
          "nsuri": "http://xbrl.sec.gov/dei/2019-01-31",
          "presentation": [
            "http://www.sec.gov/role/DocumentDocumentAndEntityInformation"
          ],
          "xbrltype": "dateItemType"
        },
        "dei_DocumentType": {
          "auth_ref": [],
          "lang": {
            "en-US": {
              "role": {
                "documentation": "The type of document being provided (such as 10-K, 10-Q, 485BPOS, etc). The document type is limited to the same value as the supporting SEC submission type, or the word 'Other'.",
                "label": "Document Type",
                "terseLabel": "Document Type"
              }
            }
          },
          "localname": "DocumentType",
          "nsuri": "http://xbrl.sec.gov/dei/2019-01-31",
          "presentation": [
            "http://www.sec.gov/role/DocumentDocumentAndEntityInformation"
          ],
          "xbrltype": "submissionTypeItemType"
        },
        "dei_EntityAddressAddressLine1": {
          "auth_ref": [],
          "lang": {
            "en-US": {
              "role": {
                "documentation": "Address Line 1 such as Attn, Building Name, Street Name",
                "label": "Entity Address, Address Line One"
              }
            }
          },
          "localname": "EntityAddressAddressLine1",
          "nsuri": "http://xbrl.sec.gov/dei/2019-01-31",
          "presentation": [
            "http://www.sec.gov/role/DocumentDocumentAndEntityInformation"
          ],
          "xbrltype": "normalizedStringItemType"
        },
        "dei_EntityAddressCityOrTown": {
          "auth_ref": [],
          "lang": {
            "en-US": {
              "role": {
                "documentation": "Name of the City or Town",
                "label": "Entity Address, City or Town"
              }
            }
          },
          "localname": "EntityAddressCityOrTown",
          "nsuri": "http://xbrl.sec.gov/dei/2019-01-31",
          "presentation": [
            "http://www.sec.gov/role/DocumentDocumentAndEntityInformation"
          ],
          "xbrltype": "normalizedStringItemType"
        },
        "dei_EntityAddressPostalZipCode": {
          "auth_ref": [],
          "lang": {
            "en-US": {
              "role": {
                "documentation": "Code for the postal or zip code",
                "label": "Entity Address, Postal Zip Code"
              }
            }
          },
          "localname": "EntityAddressPostalZipCode",
          "nsuri": "http://xbrl.sec.gov/dei/2019-01-31",
          "presentation": [
            "http://www.sec.gov/role/DocumentDocumentAndEntityInformation"
          ],
          "xbrltype": "normalizedStringItemType"
        },
        "dei_EntityAddressStateOrProvince": {
          "auth_ref": [],
          "lang": {
            "en-US": {
              "role": {
                "documentation": "Name of the state or province.",
                "label": "Entity Address, State or Province"
              }
            }
          },
          "localname": "EntityAddressStateOrProvince",
          "nsuri": "http://xbrl.sec.gov/dei/2019-01-31",
          "presentation": [
            "http://www.sec.gov/role/DocumentDocumentAndEntityInformation"
          ],
          "xbrltype": "stateOrProvinceItemType"
        },
        "dei_EntityCentralIndexKey": {
          "auth_ref": [
            "r5"
          ],
          "lang": {
            "en-US": {
              "role": {
                "documentation": "A unique 10-digit SEC-issued value to identify entities that have filed disclosures with the SEC. It is commonly abbreviated as CIK.",
                "label": "Entity Central Index Key",
                "terseLabel": "Entity Central Index Key"
              }
            }
          },
          "localname": "EntityCentralIndexKey",
          "nsuri": "http://xbrl.sec.gov/dei/2019-01-31",
          "presentation": [
            "http://www.sec.gov/role/DocumentDocumentAndEntityInformation"
          ],
          "xbrltype": "centralIndexKeyItemType"
        },
        "dei_EntityEmergingGrowthCompany": {
          "auth_ref": [
            "r5"
          ],
          "lang": {
            "en-US": {
              "role": {
                "documentation": "Indicate if registrant meets the emerging growth company criteria.",
                "label": "Entity Emerging Growth Company"
              }
            }
          },
          "localname": "EntityEmergingGrowthCompany",
          "nsuri": "http://xbrl.sec.gov/dei/2019-01-31",
          "presentation": [
            "http://www.sec.gov/role/DocumentDocumentAndEntityInformation"
          ],
          "xbrltype": "booleanItemType"
        },
        "dei_EntityFileNumber": {
          "auth_ref": [],
          "lang": {
            "en-US": {
              "role": {
                "documentation": "Commission file number. The field allows up to 17 characters. The prefix may contain 1-3 digits, the sequence number may contain 1-8 digits, the optional suffix may contain 1-4 characters, and the fields are separated with a hyphen.",
                "label": "Entity File Number"
              }
            }
          },
          "localname": "EntityFileNumber",
          "nsuri": "http://xbrl.sec.gov/dei/2019-01-31",
          "presentation": [
            "http://www.sec.gov/role/DocumentDocumentAndEntityInformation"
          ],
          "xbrltype": "fileNumberItemType"
        },
        "dei_EntityIncorporationStateCountryCode": {
          "auth_ref": [],
          "lang": {
            "en-US": {
              "role": {
                "documentation": "Two-character EDGAR code representing the state or country of incorporation.",
                "label": "Entity Incorporation, State or Country Code"
              }
            }
          },
          "localname": "EntityIncorporationStateCountryCode",
          "nsuri": "http://xbrl.sec.gov/dei/2019-01-31",
          "presentation": [
            "http://www.sec.gov/role/DocumentDocumentAndEntityInformation"
          ],
          "xbrltype": "edgarStateCountryItemType"
        },
        "dei_EntityRegistrantName": {
          "auth_ref": [
            "r5"
          ],
          "lang": {
            "en-US": {
              "role": {
                "documentation": "The exact name of the entity filing the report as specified in its charter, which is required by forms filed with the SEC.",
                "label": "Entity Registrant Name",
                "terseLabel": "Entity Registrant Name"
              }
            }
          },
          "localname": "EntityRegistrantName",
          "nsuri": "http://xbrl.sec.gov/dei/2019-01-31",
          "presentation": [
            "http://www.sec.gov/role/DocumentDocumentAndEntityInformation"
          ],
          "xbrltype": "normalizedStringItemType"
        },
        "dei_EntityTaxIdentificationNumber": {
          "auth_ref": [
            "r5"
          ],
          "lang": {
            "en-US": {
              "role": {
                "documentation": "The Tax Identification Number (TIN), also known as an Employer Identification Number (EIN), is a unique 9-digit value assigned by the IRS.",
                "label": "Entity Tax Identification Number"
              }
            }
          },
          "localname": "EntityTaxIdentificationNumber",
          "nsuri": "http://xbrl.sec.gov/dei/2019-01-31",
          "presentation": [
            "http://www.sec.gov/role/DocumentDocumentAndEntityInformation"
          ],
          "xbrltype": "employerIdItemType"
        },
        "dei_LocalPhoneNumber": {
          "auth_ref": [],
          "lang": {
            "en-US": {
              "role": {
                "documentation": "Local phone number for entity.",
                "label": "Local Phone Number"
              }
            }
          },
          "localname": "LocalPhoneNumber",
          "nsuri": "http://xbrl.sec.gov/dei/2019-01-31",
          "presentation": [
            "http://www.sec.gov/role/DocumentDocumentAndEntityInformation"
          ],
          "xbrltype": "normalizedStringItemType"
        },
        "dei_PreCommencementIssuerTenderOffer": {
          "auth_ref": [
            "r2"
          ],
          "lang": {
            "en-US": {
              "role": {
                "documentation": "Boolean flag that is true when the Form 8-K filing is intended to satisfy the filing obligation of the registrant as pre-commencement communications pursuant to Rule 13e-4(c) under the Exchange Act.",
                "label": "Pre Commencement Issuer Tender Offer"
              }
            }
          },
          "localname": "PreCommencementIssuerTenderOffer",
          "nsuri": "http://xbrl.sec.gov/dei/2019-01-31",
          "presentation": [
            "http://www.sec.gov/role/DocumentDocumentAndEntityInformation"
          ],
          "xbrltype": "booleanItemType"
        },
        "dei_PreCommencementTenderOffer": {
          "auth_ref": [
            "r3"
          ],
          "lang": {
            "en-US": {
              "role": {
                "documentation": "Boolean flag that is true when the Form 8-K filing is intended to satisfy the filing obligation of the registrant as pre-commencement communications pursuant to Rule 14d-2(b) under the Exchange Act.",
                "label": "Pre Commencement Tender Offer"
              }
            }
          },
          "localname": "PreCommencementTenderOffer",
          "nsuri": "http://xbrl.sec.gov/dei/2019-01-31",
          "presentation": [
            "http://www.sec.gov/role/DocumentDocumentAndEntityInformation"
          ],
          "xbrltype": "booleanItemType"
        },
        "dei_Security12bTitle": {
          "auth_ref": [
            "r0"
          ],
          "lang": {
            "en-US": {
              "role": {
                "documentation": "Title of a 12(b) registered security.",
                "label": "Title of 12(b) Security"
              }
            }
          },
          "localname": "Security12bTitle",
          "nsuri": "http://xbrl.sec.gov/dei/2019-01-31",
          "presentation": [
            "http://www.sec.gov/role/DocumentDocumentAndEntityInformation"
          ],
          "xbrltype": "securityTitleItemType"
        },
        "dei_SecurityExchangeName": {
          "auth_ref": [
            "r1"
          ],
          "lang": {
            "en-US": {
              "role": {
                "documentation": "Name of the Exchange on which a security is registered.",
                "label": "Security Exchange Name"
              }
            }
          },
          "localname": "SecurityExchangeName",
          "nsuri": "http://xbrl.sec.gov/dei/2019-01-31",
          "presentation": [
            "http://www.sec.gov/role/DocumentDocumentAndEntityInformation"
          ],
          "xbrltype": "edgarExchangeCodeItemType"
        },
        "dei_SolicitingMaterial": {
          "auth_ref": [
            "r4"
          ],
          "lang": {
            "en-US": {
              "role": {
                "documentation": "Boolean flag that is true when the Form 8-K filing is intended to satisfy the filing obligation of the registrant as soliciting material pursuant to Rule 14a-12 under the Exchange Act.",
                "label": "Soliciting Material"
              }
            }
          },
          "localname": "SolicitingMaterial",
          "nsuri": "http://xbrl.sec.gov/dei/2019-01-31",
          "presentation": [
            "http://www.sec.gov/role/DocumentDocumentAndEntityInformation"
          ],
          "xbrltype": "booleanItemType"
        },
        "dei_TradingSymbol": {
          "auth_ref": [],
          "lang": {
            "en-US": {
              "role": {
                "documentation": "Trading symbol of an instrument as listed on an exchange.",
                "label": "Trading Symbol",
                "terseLabel": "Trading Symbol"
              }
            }
          },
          "localname": "TradingSymbol",
          "nsuri": "http://xbrl.sec.gov/dei/2019-01-31",
          "presentation": [
            "http://www.sec.gov/role/DocumentDocumentAndEntityInformation"
          ],
          "xbrltype": "tradingSymbolItemType"
        },
        "dei_WrittenCommunications": {
          "auth_ref": [
            "r6"
          ],
          "lang": {
            "en-US": {
              "role": {
                "documentation": "Boolean flag that is true when the Form 8-K filing is intended to satisfy the filing obligation of the registrant as written communications pursuant to Rule 425 under the Securities Act.",
                "label": "Written Communications"
              }
            }
          },
          "localname": "WrittenCommunications",
          "nsuri": "http://xbrl.sec.gov/dei/2019-01-31",
          "presentation": [
            "http://www.sec.gov/role/DocumentDocumentAndEntityInformation"
          ],
          "xbrltype": "booleanItemType"
        }
      },
      "unitCount": 0
    }
  },
  "std_ref": {
    "r0": {
      "Name": "Exchange Act",
      "Number": "240",
      "Publisher": "SEC",
      "Section": "12",
      "Subsection": "b"
    },
    "r1": {
      "Name": "Exchange Act",
      "Number": "240",
      "Publisher": "SEC",
      "Section": "12",
      "Subsection": "d1-1"
    },
    "r2": {
      "Name": "Exchange Act",
      "Number": "240",
      "Publisher": "SEC",
      "Section": "13e",
      "Subsection": "4c"
    },
    "r3": {
      "Name": "Exchange Act",
      "Number": "240",
      "Publisher": "SEC",
      "Section": "14d",
      "Subsection": "2b"
    },
    "r4": {
      "Name": "Exchange Act",
      "Number": "240",
      "Publisher": "SEC",
      "Section": "14a",
      "Subsection": "12"
    },
    "r5": {
      "Name": "Regulation 12B",
      "Number": "240",
      "Publisher": "SEC",
      "Section": "12",
      "Subsection": "b-2"
    },
    "r6": {
      "Name": "Securities Act",
      "Number": "230",
      "Publisher": "SEC",
      "Section": "425"
    }
  },
  "version": "2.1"
}
```
